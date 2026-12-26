# ============================================================================
#  VN9 Alpha 评审包：CG 鉴赏 28 槽位全部置为已解锁，便于验收时逐张浏览。
#  正式发行时删除本文件，恢复引擎默认的剧情解锁节奏。
# ============================================================================

init 4 python:
    try:
        # b_gallery 修复：去掉 Alpha 评审包的全量预解锁；旧演示版白名单按版本号清一次，
        # 之后只随正文 fv_unlock_cg 累积。
        if getattr(persistent, "fv_cg_bag_v1", None) is None:
            persistent.vn9_cg = set()
            persistent.fv_cg_bag_v1 = True
    except Exception:
        pass
