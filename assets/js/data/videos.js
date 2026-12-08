/* Videos page (#videos): videos chosen by the owner.
   id = YouTube video id, start = seconds to start from, picture = assets/img/vid/<id>.jpg (saved from YouTube).
   file = our own copy (music removed, owner 30 Nov 2026) in assets/video/ - played on the site instead of YouTube. */
window.AAT_VIDEOS = [
  { id: "XoAK8SuHalo", file: "assets/video/XoAK8SuHalo.mp4", title: { ar: "أفران شمسية مجانية مصنوعة في أفغانستان للطبخ", en: "Free solar ovens made in Afghanistan for cooking" } },
  { id: "aqDpH1NzT4w", file: "assets/video/aqDpH1NzT4w.mp4", title: { ar: "قفزة نفطية كبيرة: أفغانستان تنتج 3000 طن نفط يومياً", en: "A big leap in oil: Afghanistan produces 3,000 tonnes of oil a day" } },
  { id: "nXeR5-8L3Ws", file: "assets/video/nXeR5-8L3Ws.mp4", title: { ar: "ثورة صناعية في هرات: 1300 مصنع يغيّرون أفغانستان", en: "Industrial revolution in Herat: 1,300 factories changing Afghanistan" } },
  { id: "y4vRbvuJGWI", file: "assets/video/y4vRbvuJGWI.mp4", title: { ar: "ماكينة صنع الزلابية", en: "Dumpling-making machine (ANKO, Taiwan)" } }
];
(function (I) {
  if (!I) return;
  var T = {
    en: { nav_videos: "Videos", vid_title: "Videos", vid_play: "Play the video", vid_yt: "Watch on YouTube" },
    ar: { nav_videos: "فيديو", vid_title: "فيديو", vid_play: "تشغيل الفيديو", vid_yt: "مشاهدة على يوتيوب" },
    "zh-TW": { nav_videos: "影片", vid_title: "影片", vid_play: "播放影片", vid_yt: "在 YouTube 觀看" },
    "zh-CN": { nav_videos: "视频", vid_title: "视频", vid_play: "播放视频", vid_yt: "在 YouTube 观看" },
    ms: { nav_videos: "Video", vid_title: "Video", vid_play: "Mainkan video", vid_yt: "Tonton di YouTube" }
  };
  Object.keys(T).forEach(function (l) { I[l] = I[l] || {}; Object.keys(T[l]).forEach(function (k) { if (!I[l][k]) I[l][k] = T[l][k]; }); });
})(window.AAT_I18N);
