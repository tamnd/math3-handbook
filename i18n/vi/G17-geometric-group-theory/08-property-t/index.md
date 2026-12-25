---
title: "Tính chất (T) của Kazhdan"
source: content/G17-geometric-group-theory/08-property-t/index.md
source_hash: "a46ec000"
translator: agent
reviewed_by: ""
---

Một nhóm có thể tác động lên một không gian Hilbert sao cho một số vectơ chỉ dịch chuyển ít mà không vectơ $\neq 0$ nào đứng yên. Với $\mathbb{Z}$, điều này dễ thực hiện (@fig:kazh-opening). Với một nhóm có tính chất (T), điều này là không thể. Nếu một tập hữu hạn các phần tử của nó chỉ dịch chuyển một vectơ rất ít, thì toàn bộ nhóm giữ cố định một vectơ ở gần đó. Đây là một điều kiện về mọi tác động của nhóm lên các không gian Hilbert, vậy mà một phép tính hữu hạn có thể chứng minh nó. Một nhóm như vậy giữ cố định một điểm trong mỗi tác động lên một cây. Các thương hữu hạn của nó cho các đồ thị có ít cạnh nhưng khó cắt thành hai phần lớn.

::: figure fig:kazh-opening {fig=g17-kazh-opening width=0.9}
Hàm $f_{25}$ trên $\mathbb{Z}$ với giá trị $\frac15$ tại $0, 1, \dots, 24$ (chấm đặc) có độ dài $1$. Ảnh tịnh tiến $\pi(2)f_{25}$ của nó (vòng tròn nhỏ) khác nó tại bốn điểm, hai điểm ở mỗi đầu. Vậy $\| \pi(2)f_{25} - f_{25} \|^2 = \frac{4}{25}$.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- kiểm tra một cặp $(S, \varepsilon)$ trên các biểu diễn của một nhóm;
- loại trừ tính chất (T) bằng một thương, một cây hoặc một nhóm con amenable có chỉ số hữu hạn;
- đi từ các vectơ hầu bất biến đến các tác động có điểm bất động và ngược lại;
- chứng minh tính chất (T) bằng các trị riêng của một đồ thị hữu hạn;
- giải thích vì sao $SL(3, \mathbb{Z})$ có tính chất (T) và vì sao các thương hữu hạn của nó tạo thành một họ đồ thị giãn nở;
- kiểm tra một tổng các bình phương trong một vành nhóm bằng các phân số chính xác.

## Kiến thức cần có

Bạn cần đồ thị Cayley (@def:wmet-word-metric), tính chất FA (@def:bsth-fa), cùng với toán tử lấy trung bình và các nhóm amenable của Chương 7 (@def:amen-group, @thm:amen-kesten). Từ giải tích, bạn cần các không gian Hilbert (@thm:hilb-decomposition), các toán tử tự liên hợp (@thm:sptr-self-adjoint), các C*-đại số giao hoán (@thm:gelf-naimark) và phép biểu diễn các phiếm hàm bằng độ đo (@thm:rmk-riesz).

Các cạnh của một đồ thị Cayley đi từ $x$ đến $xs$. Mọi tích trong đều tuyến tính theo biến thứ nhất. Một tập *đối xứng* chứa nghịch đảo của mỗi phần tử của nó.
