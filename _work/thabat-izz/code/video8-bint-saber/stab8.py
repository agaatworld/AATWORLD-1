# camera path of the handheld take from the background (bushes/wall), excluding the girl
import cv2, numpy as np, json
S = '/tmp/claude-0/-home-user/8669a2c6-823d-5c8d-abc7-7cd4bd87201e/scratchpad/'
F = json.load(open(S + 'q8/track.json'))['faces']          # [x, y, w, h] per frame (source px)
cap = cv2.VideoCapture(S + 'v69/h8.mp4'); D = 4.0
prev = None; T = [np.eye(3)]; n = 0; ok_pts = []
while True:
    ok, f = cap.read()
    if not ok: break
    g = cv2.cvtColor(cv2.resize(f, (360, 640), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY)
    if prev is not None:
        fb = F[n - 1]
        m = np.full(g.shape, 255, np.uint8)
        if fb:
            x, y, w, h = [v / D for v in fb]
            cv2.rectangle(m, (int(x - 1.1 * w), int(y - 0.35 * h)), (int(x + 2.1 * w), 640), 0, -1)   # the girl (head, body, hands)
        p0 = cv2.goodFeaturesToTrack(prev, 400, 0.01, 6, mask=m)
        A = None
        if p0 is not None and len(p0) > 12:
            p1, st, _ = cv2.calcOpticalFlowPyrLK(prev, g, p0, None, winSize=(21, 21), maxLevel=3)
            gd = st.ravel() == 1
            if gd.sum() > 10:
                A, inl = cv2.estimateAffinePartial2D(p0[gd], p1[gd], method=cv2.RANSAC, ransacReprojThreshold=1.5)
                ok_pts.append(int(inl.sum()) if inl is not None else 0)
        if A is None: A = np.float32([[1, 0, 0], [0, 1, 0]])
        A = A.astype(np.float64); A[:, 2] *= D
        M = np.vstack([A, [0, 0, 1]])                         # frame n-1 → frame n
        T.append(M @ T[-1])                                   # frame 0 → frame n
    prev = g; n += 1
P = []
for M in T:
    s = np.sqrt(abs(np.linalg.det(M[:2, :2]))); a = np.arctan2(M[1, 0], M[0, 0])
    P.append([float(M[0, 2]), float(M[1, 2]), float(a), float(np.log(s))])
json.dump(dict(path=P, inliers=ok_pts), open(S + 'q8/campath.json', 'w'))
P = np.array(P); print(n, 'frames; inliers min/median', min(ok_pts), int(np.median(ok_pts)))
print('tx range', P[:, 0].min().round(1), P[:, 0].max().round(1), ' ty range', P[:, 1].min().round(1), P[:, 1].max().round(1),
      ' rot deg', np.degrees(P[:, 2]).min().round(2), np.degrees(P[:, 2]).max().round(2), ' scale', np.exp(P[:, 3]).min().round(3), np.exp(P[:, 3]).max().round(3))
