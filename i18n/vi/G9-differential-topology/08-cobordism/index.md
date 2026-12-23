---
title: "Cobordism"
source: content/G9-differential-topology/08-cobordism/index.md
source_hash: "6acdf36d"
translator: agent
reviewed_by: ""
---

Lấy một chiếc quần và chỉ nhìn các đường viền của nó. Ở trên có một đường tròn, ở dưới có hai. Phần vải ở giữa là một mặt compact, và ba đường tròn là biên của nó. @fig:cobd-opening vẽ mặt đó như một đoạn phim: các lát cắt ngang bắt đầu bằng một đường tròn, đường tròn thắt lại ở giữa, tự cắt mình trong một thời điểm, rồi trở thành hai đường tròn.

::: figure fig:cobd-opening {fig=g9-cobd-opening width=1.0}
(a) Một chiếc quần $W$, tức là một mặt có biên gồm đường tròn $M$ và hai đường tròn của $M'$. (b) Năm lát cắt của $W$, từ trên xuống dưới. Lát cắt thứ ba đi qua điểm yên ngựa của độ cao.
:::

Chương này xếp hai đa tạp đóng vào cùng một lớp nếu chúng cùng nhau tạo thành biên của một đa tạp compact. Khi đó một mặt xuyến và một mặt cầu là như nhau, còn một mặt phẳng xạ ảnh và một mặt cầu thì không. Quan hệ này quên đi nhiều thông tin, nên chỉ có ít lớp, và có thể cộng và nhân các lớp với nhau. Cùng ý tưởng đó, khi có thêm khung pháp, cho phép đếm các ánh xạ từ một mặt cầu vào một mặt cầu có số chiều nhỏ hơn: hình vẽ của một đường tròn cùng với khung pháp của nó đại diện cho một ánh xạ $S^3 \to S^2$. Có bao nhiêu ánh xạ như thế, và những số nào chứng tỏ rằng một đa tạp không phải là biên?

Nếu bạn tự đọc, hãy đọc các Mục 8.1, 8.2, 8.3 và 8.6 trước. Chương 9 dựa trên các cobordism và các quai của chúng, còn Chương 10 cần ký số và @eq:cobd-l-genus. Các Mục 8.4, 8.5 và 8.7 có thể để lại cho lần đọc thứ hai. Không chương nào về sau của cuốn này cần đến chúng, và bạn có thể tạm tin những gì Mục 8.6 trích từ Mục 8.5.

## Mục tiêu

Sau chương này bạn có thể:

- xác định xem một đa tạp đóng có số chiều không vượt quá $2$ có phải là biên hay không, và tính toán với các lớp trong $\mathfrak{N}_n$ và $\Omega_n$;
- biến một cobordism thành một chuỗi các phẫu thuật, và làm cho một đa tạp có số chiều ít nhất là $4$ trở thành đơn liên bằng các phẫu thuật;
- đi từ một ánh xạ $M \to S^k$ đến một đa tạp con có khung pháp và ngược lại;
- tìm lớp của một ánh xạ $S^3 \to S^2$ từ một số móc nối, và lớp của một ánh xạ $S^{n+1} \to S^n$ từ số vòng quay của một khung pháp;
- giải thích cách một ánh xạ vào một không gian Thom mô tả một đa tạp đóng, sai khác một cobordism;
- tính ký số của một đa tạp và của một dạng nguyên, và dùng ký số để chứng tỏ rằng một đa tạp không phải là biên;
- tìm số chiều của $\mathfrak{N}_n$ và hạng của $\Omega_n$ từ các hàm sinh.

## Kiến thức cần có

Từ Chương 2 bạn cần các định lý về tính hoành (@thm:trnv-extension, @thm:trnv-parametric), nghịch ảnh có biên (@thm:trnv-preimage-boundary) và các đĩa được nhúng (@prop:trnv-discs). Từ Chương 4 bạn cần bậc, định lý Poincaré-Hopf (@thm:oint-poincare-hopf) và số móc nối (@def:oint-linking-number). Từ Chương 5 bạn cần các ống (@thm:tubn-tubular) và phép dán (@prop:tubn-gluing). Từ Chương 7 bạn cần phẫu thuật cùng với vết của nó (@def:hndl-surgery, @prop:hndl-trace) và đối ngẫu cho đa tạp có biên (@thm:hndl-duality).

Từ G4 bạn cần định lý Stokes (@thm:stk-stokes) và [[boundary-orientation|định hướng biên]]. Từ G5 bạn cần [[fundamental-group|nhóm cơ bản]] cùng với định lý van Kampen (@thm:svk-van-kampen), [[cup-product|tích cup]], [[fundamental-class|lớp cơ bản]] và bất biến Hopf (@def:cup-hopf-invariant). Từ đại số tuyến tính bạn cần ký số của một dạng đối xứng (@def:form-signature).
