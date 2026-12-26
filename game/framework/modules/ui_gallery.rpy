#  VN3 • CG 画廊（P0：已解锁卡片进全屏查看器；未解锁保持锁定）。

init offset = 1

init python:

    VN3_GALLERY = [
        {"id": "cg%02d" % i}
        for i in range(1, VN3_CG_TOTAL + 1)
    ]
    VN3_GALLERY_PER_PAGE = 6


style vn3_gallery_page_button is button:
    background None
    hover_background None
    selected_background None
    insensitive_background None
    xpadding 14
    ypadding 6

style vn3_gallery_page_button_text is vn3_text:
    size 18
    color VN3_DIM
    hover_color VN3_GOLD_SOFT
    insensitive_color VN3_FAINT
    xalign 0.5
    yalign 0.5

style vn3_gallery_page_label is vn3_text:
    size 18
    color VN3_DIM
    xalign 0.5
    yalign 0.5


screen vn3_gallery_card(entry, index, delay=0.0):
    $ cid = entry["id"]
    # 旧闸门 OR 实见集合；状态非 ok / missing 的仍锁（D 集收口 2026-12-07）
    $ openable = vn9_cg_openable(cid) or (vn9_cg_status(cid) == "ok" and fv_cg_seen(cid) and not fv_cg_seen_blocked(cid))
    $ lock_label = vn9_cg_lock_label(cid)
    $ thumb_path = "images/cg_thumb/%s.png" % cid

    button:
        background "vn3_card_dark"
        hover_background "vn3_card_dark_hover"
        xsize 462
        ysize 360
        padding (0, 0)
        sensitive openable
        if openable:
            action Show("fv_cg_viewer", cg=cid)
        else:
            action NullAction()
        at vn3_row_in(delay)

        fixed:
            xsize 462
            ysize 360

            fixed:
                xpos 18
                ypos 20
                xsize 426
                ysize 240

                if openable:
                    add thumb_path xysize (426, 240)
                else:
                    add Solid("#120F0C") xysize (426, 240)
                    add "gui/icons/lock_hover.png":
                        xysize (56, 48)
                        xalign 0.5
                        ypos 80
                        alpha 0.5

            if not openable:
                text lock_label:
                    style "vn3_card_sub"
                    xalign 0.5
                    ypos 314


screen gallery():

    tag menu

    default gallery_page = 0
    $ pages = (len(VN3_GALLERY) + VN3_GALLERY_PER_PAGE - 1) // VN3_GALLERY_PER_PAGE
    $ lo = gallery_page * VN3_GALLERY_PER_PAGE
    $ hi = min(lo + VN3_GALLERY_PER_PAGE, len(VN3_GALLERY))

    use game_menu("CG 画廊", scroll="viewport"):

        vbox:
            spacing 16
            xalign 0.5
            xsize 1430

            hbox:
                spacing 10
                xalign 0.5

                textbutton "上一页":
                    style "vn3_gallery_page_button"
                    text_style "vn3_gallery_page_button_text"
                    sensitive gallery_page > 0
                    action SetScreenVariable("gallery_page", max(0, gallery_page - 1))

                text "第 [gallery_page + 1] / [pages] 页":
                    style "vn3_gallery_page_label"
                    xalign 0.5
                    yalign 0.5

                textbutton "下一页":
                    style "vn3_gallery_page_button"
                    text_style "vn3_gallery_page_button_text"
                    sensitive gallery_page < pages - 1
                    action SetScreenVariable("gallery_page", min(pages - 1, gallery_page + 1))

            grid 3 2:
                xalign 0.5
                spacing 18

                for i, entry in enumerate(VN3_GALLERY[lo:hi]):
                    use vn3_gallery_card(entry, lo + i, delay=vn3_stagger(i))
