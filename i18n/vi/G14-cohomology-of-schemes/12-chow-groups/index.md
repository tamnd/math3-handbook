---
title: "Các nhóm Chow và các lớp Chern thứ nhất"
source: content/G14-cohomology-of-schemes/12-chow-groups/index.md
source_hash: "8cf536f0"
translator: agent
reviewed_by: ""
---

Hai đường conic trong mặt phẳng cắt nhau tại bốn điểm. Vậy một đường conic $C$ cắt chính nó tại bao nhiêu điểm? Ta dịch chuyển một bản của nó một chút, và bốn điểm hiện ra trên $C$. Một phép dịch chuyển khác cho ta bốn điểm khác (@fig:chgr-moves). Vậy câu trả lời không phải là một tập điểm. Đó là một lớp các tổng của các điểm.

::: figure fig:chgr-moves {fig=g14-chgr-moves width=0.95}
Một đường tròn $C$ và hai phép dịch chuyển nó thành một elip. Mỗi phép dịch chuyển đánh dấu bốn điểm trên $C$, và các điểm này giữ nguyên khi phép dịch chuyển nhỏ dần.
:::

Chương này định nghĩa các lớp như vậy ở mọi số chiều, trên mọi lược đồ tách kiểu hữu hạn trên một trường. Các tổng hình thức của các đa tạp con là các chu trình, và các ước của các hàm hữu tỉ được tính là không. Các nhóm thương là các nhóm Chow. Các cấu xạ riêng đẩy các lớp tới, và các cấu xạ phẳng có số chiều tương đối không đổi kéo chúng lùi lại.

Một phân thớ đường cắt một lớp có số chiều $k$ xuống số chiều $k - 1$: ta lấy các không điểm và cực điểm của một lát cắt hữu tỉ. Định lý chính nói rằng hai phép cắt như vậy giao hoán với nhau.

## Mục tiêu

Sau chương này bạn có thể:

- tìm chu trình của một lược đồ và cấp của một hàm tại một điểm kỳ dị;
- tính các phép đẩy tới, các phép kéo lùi phẳng và bậc của các chu trình;
- tính các nhóm Chow đơn giản bằng phép cắt bỏ, bằng các phân thớ afin và bằng bậc;
- cắt một lớp bằng một phân thớ đường, và so sánh bậc với các số giao của Chương 9.

## Kiến thức cần có

Từ A5 bạn cần chuẩn của một mở rộng trường (@def:fext-norm-trace, @prop:fext-norm-multiplicative), và từ A6 bạn cần độ dài (@thm:flen-length-additive). Từ A7 bạn cần các vành Artin (@thm:nart-structure), định lý iđêan chính Krull (@thm:kpit-principal), tính đi xuống (@thm:flt-going-down) và các vành định giá rời rạc (@thm:dede-dvr).

Từ G13 bạn cần số chiều và phép chuẩn hóa (@prop:mph-dimension, @thm:mph-normalization), các thớ của các cấu xạ phẳng (@cor:flm-equal-dimension), các ước (@def:lbd-class-group, @thm:lbd-cartier-pic, @thm:lbd-factorial) và các phép nổ (@prop:prj-blow-up-pieces, @thm:lbd-blow-up).

Từ cuốn sách này bạn cần các cấu xạ hữu hạn (@cor:cohb-finite), các bộ lọc của các bó (@lem:sfin-devissage), các đa thức Hilbert (@def:hpol-polynomial) và các số giao (@def:hpol-intersection, @prop:hpol-intersection, @eq:hpol-two-ideals, @def:rrsf-intersection). Các ví dụ và bài tập dùng @prop:rrcv-genus-one, @thm:rrcv-singular-picard và @thm:rrsf-factorial.
