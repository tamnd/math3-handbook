---
title: "Lý thuyết giao định hướng và định lý Poincaré-Hopf"
source: content/G9-differential-topology/04-oriented-intersection/index.md
source_hash: "5a2ffc3b"
translator: agent
reviewed_by: ""
---

Hãy chải tóc cho một mặt cầu, và ở đâu đó tóc sẽ dựng đứng lên. Hãy vẽ các mũi tên trên một mặt xuyến, và không cần có chỗ nào như vậy. Hãy lần theo hai vòng dây khép kín, và một công thức với hai tích phân cho bạn biết vòng này đi quanh vòng kia bao nhiêu lần. Các câu trả lời là những số nguyên $2$, $0$ và, chẳng hạn, $-3$. Mỗi số đến từ các giao điểm có mang dấu, như trong @fig:oint-opening. Những đa tạp nào có một trường mũi tên không có không điểm, và tại sao số không điểm, đếm có dấu, chỉ phụ thuộc vào hình dạng?

::: figure fig:oint-opening {fig=g9-oint-opening width=0.9}
Mỗi giao điểm của đường cong có hướng $X$ với đường có hướng $Z$ mang dấu $+1$ nếu $X$ đi từ trái sang phải, và mang dấu $-1$ nếu không. (a) Trong mặt phẳng, tổng là $0$. (b) Trên mặt xuyến, vẽ dưới dạng một hình vuông có các cạnh được dán với nhau, đường cong bị uốn cong có tổng là $1 - 1 + 1 = 1$.
:::

Chương này đếm có dấu. Phép đếm ở Chương 3 cho một tính chẵn lẻ, và khi có định hướng, nó cho một số nguyên. Số nguyên đó phân loại các ánh xạ vào một mặt cầu, tính đặc trưng Euler từ các không điểm của một trường, và đo xem hai đường cong móc vào nhau thế nào.

## Mục tiêu

Sau chương này bạn có thể:

- định hướng nghịch ảnh của một đa tạp con, và tính dấu xuất hiện khi lấy biên;
- tính một số giao, một bậc và một số tự giao từ một hình vẽ trong đó các đối tượng hoành với nhau;
- xác định hai ánh xạ vào một mặt cầu có đồng luân với nhau hay không, và một ánh xạ trên biên có mở rộng được hay không;
- tìm chỉ số của một không điểm của một trường vectơ, và dùng tổng các chỉ số để tính $\chi(M)$ hoặc để chứng minh rằng có một không điểm;
- viết một số giao dưới dạng tích phân của một tích các dạng;
- đếm có dấu các điểm bất động của một ánh xạ, từ tác động của nó lên đối đồng điều;
- tính một số móc nối theo ba cách: như một bậc, từ một mặt có biên là một trong hai đường cong, và từ một sơ đồ.

## Kiến thức cần có

Từ Chương 2 bạn cần các nghịch ảnh có biên (@thm:trnv-preimage-boundary), các định lý về tính hoành (@thm:trnv-homotopy, @cor:trnv-fixed-boundary, @thm:trnv-parametric), phép xấp xỉ trơn (@thm:trnv-whitney-approximation) và ống của một đa tạp con compact (@lem:trnv-compact-tube). Từ Chương 3 bạn cần ý tưởng đếm theo modulo $2$ (@def:mint-intersection-number, @thm:mint-homotopy). Từ G4 bạn cần các [[orientation-of-manifold|định hướng]] cùng với [[boundary-orientation|định hướng biên]] (@def:stk-boundary-orientation), định lý Stokes (@thm:stk-stokes), [[de-rham-cohomology|đối đồng điều de Rham]] với [[poincare-duality|đối ngẫu Poincaré]] (@prop:drc-poincare-duality) và [[degree-of-smooth-map|bậc]] (@def:drc-degree). Từ G5 bạn cần [[fundamental-class|lớp cơ bản]] (@thm:pdual-fundamental-class) và [[lefschetz-number|số Lefschetz]] (@def:lef-number).
