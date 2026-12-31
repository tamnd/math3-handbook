---
title: Lĩnh vực này đang đi về đâu
source: content/F10-topos-theory/12-topos-mathlib/08-tmlb-outlook.md
source_hash: "9cf156dd"
translator: agent
reviewed_by: ""
---

Mục cuối cùng này nêu bốn hướng của các công trình hiện nay. Mỗi khẳng định gần đây có ngày của nó và trạng thái của nó vào ngày 29 tháng 12 năm 2026. Một bản tiền ấn phẩm là một bài báo mà chưa có tạp chí nào chấp nhận, nên khẳng định của nó chưa được bình duyệt.

## Topos bậc cao và tính đơn trị

Một $(\infty,1)$-topos thay các tập bằng các không gian, hay các kiểu đồng luân. Cuốn sách của Lurie phát triển lý thuyết này [@lurie2009], và Tập sách X1 của bộ sách này trình bày nó. Năm 2019, Shulman đưa ra một chứng minh rằng mỗi topos như vậy có một mô hình diễn giải lý thuyết kiểu đồng luân với các vũ trụ ngặt và đơn trị [@shulman2019]. Điều này nối lĩnh vực này với nền tảng đơn trị, chủ đề của Tập sách F23. Vào ngày chúng tôi kiểm tra, trang arXiv của công trình đó không nêu tạp chí nào, nên nó là một bản tiền ấn phẩm.

Ba bản tiền ấn phẩm của tháng 12 năm 2026 đưa ra các khẳng định trong lĩnh vực này. Maruyama (ngày 1 tháng 12) và Petrowitsch (ngày 7 tháng 12) mỗi người khẳng định đã chứng minh rằng lý thuyết kiểu đồng luân là ngôn ngữ nội tại của các $(\infty,1)$-topos sơ cấp [@maruyama2026; @petrowitsch2026]. Cả hai bài báo đều quy giả thuyết này cho Kapulkin và Lumsdaine, và chúng dùng các phương pháp khác nhau. Petrowitsch giả thiết có đủ các bản số không đạt tới được, và Maruyama giả thiết có đủ các vũ trụ đơn trị. Dheer (ngày 14 tháng 12) khẳng định rằng mỗi $(\infty,1)$-topos là phạm trù các bó trên một site nhỏ nào đó [@dheer2026]. Với các topos thông thường, mỗi topos con của $\mathsf{PSh}(\mathcal{C})$ là topos các bó đối với một tôpô trên chính $\mathcal{C}$ (@cor:lawt-subtoposes-presheaves). Bản tiền ấn phẩm nhắc lại rằng điều này sai với các $(\infty,1)$-phạm trù, nên chứng minh của nó thay đổi phạm trù $\mathcal{C}$. Ba khẳng định này là mới, và vào ngày chúng tôi kiểm tra, các trang arXiv của chúng không nêu tạp chí nào.

## Tập cô đặc và tập pyknotic

Một tập cô đặc là một bó tập hợp trên phạm trù các không gian Hausdorff compact, với một cận cho kích thước của các không gian này. Các phủ của nó là các họ hữu hạn toàn ánh đồng thời. Mathlib định nghĩa `CondensedSet` là `Sheaf (coherentTopology CompHaus.{u}) (Type (u + 1))`. Các cấp là các cấp của Mục 12.3: site là lớn, nên các giá trị nằm ở vũ trụ cao hơn một bậc. Bổ đề `CompHaus.effectiveEpiFamily_tfae` chỉ ra rằng các phủ của tôpô mạch lạc này là các phủ nêu trên. Mathlib không có cận cho kích thước. Barwick và Haine nghiên cứu cùng ý tưởng này dưới tên tập pyknotic, dưới dạng các bó trên site các không gian Hausdorff compact [@barwickhaine2019]. Tệp của Mathlib định nghĩa `CondensedSet` trích dẫn Clausen và Scholze cũng như Barwick và Haine, và nó nói rằng định nghĩa của nó gần hơn với các vật pyknotic của hai tác giả sau. Thí nghiệm tensor lỏng (liquid tensor experiment) đã kiểm tra một định lý chính của Clausen và Scholze trong Lean. Đến tháng 6 năm 2021, phần khó nhất đã hoàn thành [@scholze2021], và toàn bộ chứng minh được hoàn thành vào ngày 14 tháng 7 năm 2022 [@commelin2022]. Tại commit mà chúng tôi dùng, 33 tệp của Mathlib chứa từ “Condensed”. Tập sách X6 tiếp tục hướng này.

## Topos như những cầu nối

Một topos có thể có nhiều site, và các site khác nhau có thể trình bày các lý thuyết khác nhau. Chương trình topos như những cầu nối của Caramello dùng điều này để chuyển các kết quả giữa hai lý thuyết có cùng một topos phân loại (Chương 10) [@caramello2018].

## Các bài toán của Lawvere

Năm 2009, Lawvere công bố một danh sách các bài toán mở trong lý thuyết topos [@horakamiomaehara2025]. Kamio và Hora đã giải bài toán thứ nhất: họ dựng một topos Grothendieck có một lớp thực sự các topos thương [@kamiohora2024]. Phiên bản đầu tiên của họ xuất hiện trên arXiv ngày 24 tháng 7 năm 2024, và bài báo được đăng trên *Advances in Mathematics* năm 2026. Một bài báo năm 2024 của Hora mô tả các thương siêu liên thông (hyperconnected quotient) của một topos bằng các vật bên trong nó [@hora2024]. Hora, Kamio và Maehara khẳng định đã giải được bài toán thứ tư, về các mức của topos các tập đơn hình đối xứng [@horakamiomaehara2025]. Các phiên bản của họ có ngày 5 tháng 3 và 25 tháng 3 năm 2025. Vào ngày chúng tôi kiểm tra, trang arXiv không nêu tạp chí nào, nên khẳng định này là một bản tiền ấn phẩm. Mục này không nêu trạng thái của các bài toán khác trong danh sách.

::: check chk:tmlb-outlook
Mathlib chọn những cấp vũ trụ nào cho các tập cô đặc, và vì sao các giá trị không nằm trong `Type u`?
:::
