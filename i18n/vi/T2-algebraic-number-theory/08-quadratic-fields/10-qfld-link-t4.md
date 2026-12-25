---
title: "Liên kết: phép nhân phức"
source: content/T2-algebraic-number-theory/08-quadratic-fields/10-qfld-link-t4.md
source_hash: "5bd96d4b"
translator: agent
reviewed_by: ""
---

Mục này dành cho bạn đọc của T4, tập về các đường cong eliptic. Các chương sau không phụ thuộc vào nó. Chương 10 của tập đó gặp lại các dạng rút gọn của @sec:qfld-forms, dưới dạng các điểm của nửa mặt phẳng trên.

## Các lớp iđêan như các đường cong eliptic {#sec:qfld-link-curves link=T4}

Cho $d < 0$ là một biệt thức cơ bản. Một iđêan $\mathfrak{a}$ là một dàn trong $\mathbb{C}$, và thương $\mathbb{C}/\mathfrak{a}$ là một xuyến. Nó là nhóm các điểm phức của một đường cong eliptic. Hai dàn cho các đường cong đẳng cấu khi và chỉ khi dàn này là một bội phức của dàn kia. Giả sử $\mathfrak{b} = \lambda\mathfrak{a}$ với $\lambda \in \mathbb{C}$. Khi đó $\lambda$ là một thương của hai phần tử của $K$, nên $\lambda \in K^\times$. Vậy các lớp đẳng cấu của các đường cong $\mathbb{C}/\mathfrak{a}$ là $h(d)$ lớp iđêan.

Các đường cong này có nhiều ánh xạ vào chính nó hơn các đường cong khác. Với $\alpha \in \mathcal{O}_K$ ta có $\alpha\mathfrak{a} \subseteq \mathfrak{a}$, nên phép nhân với $\alpha$ tác động trên $\mathbb{C}/\mathfrak{a}$. Điều này được gọi là phép nhân phức. Một xuyến $\mathbb{C}/(\mathbb{Z} + \mathbb{Z}\tau)$ chỉ có các phép nhân với số nguyên, trừ khi $\tau$ là một nghiệm của một phương trình bậc hai với hệ số nguyên.

Trong tọa độ $\tau$ của nửa mặt phẳng trên, lớp của $[a, b, c]$ là điểm $\tau = (-b + \sqrt d)/(2a)$. Đây là $-\theta'$ với nghiệm $\theta$ của @eq:qfld-root. Vậy dàn $\mathbb{Z} + \mathbb{Z}\tau$ ứng với iđêan liên hợp, có lớp là nghịch đảo của lớp của $[a, b, c]$. Mỗi lớp vẫn xuất hiện một lần. Một dạng rút gọn là một điểm trong miền của @fig:qfld-shapes. Miền đó là miền cơ bản của $\mathrm{SL}_2(\mathbb{Z})$ trong T4.

## Vì sao số lớp 1 cho một giá trị hữu tỉ

T4 nghiên cứu hàm $j(\tau)$, hàm có cùng giá trị tại $\tau$ và $\tau_1$ khi và chỉ khi các dàn $\mathbb{Z} + \mathbb{Z}\tau$ và $\mathbb{Z} + \mathbb{Z}\tau_1$ là bội của nhau. Vậy biệt thức $d$ cho $h(d)$ số khác nhau $j(\tau)$. Lý thuyết cho thấy chúng là các nghiệm của một đa thức bậc $h(d)$ với hệ số nguyên và hệ số cao nhất $1$ [@cox2013, Chapter 3]. Nếu $h(d) = 1$ thì đa thức này có bậc $1$, và $j(\tau)$ là một số nguyên. Với $d = -163$ nó là $-640320^3$. Từ giá trị này ta được rằng
$$ e^{\pi\sqrt{163}} = 262537412640768743.99999999999925\dots $$
rất gần một số nguyên, cụ thể là $640320^3 + 744$. Chính trường này giải thích bốn mươi số nguyên tố của Euler.

Với $h(d) > 1$, các số $j(\tau)$ sinh ra một mở rộng của $K$ có bậc $h(d)$. Với $d = -56$, mở rộng này đứng sau đa thức của @eq:qfld-fourteen. Theo cách đó, T4 và lý thuyết trường các lớp tiếp tục câu hỏi của @sec:qfld-opening ở nơi các đồng dư dừng lại.
