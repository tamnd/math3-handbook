---
title: "Tóm tắt"
source: content/D13-posets-lattices-matroids/05-birkhoff-representation/summary.md
source_hash: "57a8e7df"
translator: agent
reviewed_by: ""
---

- Các tập dưới của một tập sắp thứ tự hữu hạn $P$, sắp theo quan hệ bao hàm, lập thành một dàn phân phối $J(P)$, với hợp là hội và giao của tập hợp là giao trong dàn (@def:brk-down-sets). Dàn này phân bậc với hạng $\lvert P \rvert$, và mỗi quan hệ phủ thêm một phần tử (@eq:brk-cover).
- Các xích tối đại của $J(P)$ là các mở rộng tuyến tính của $P$ (@prop:brk-maximal-chains). Các phần tử bất khả quy đối với hội của $J(P)$ là các tập dưới chính ${\downarrow} x$, và chúng lập thành một bản sao của $P$ (@prop:brk-principal).
- Định lý Birkhoff: một dàn phân phối hữu hạn $L$ đẳng cấu với $J(\operatorname{Irr}(L))$ qua $\varphi(x) = \{j \in \operatorname{Irr}(L) : j \le x\}$, và tập sắp thứ tự có tính chất này là duy nhất sai khác một phép đẳng cấu (@thm:brk-birkhoff). Chứng minh dùng sự kiện: một phần tử bất khả quy đối với hội của một dàn phân phối là nguyên tố đối với hội.
- Vậy $L$ phân bậc với hạng $\lvert \operatorname{Irr}(L) \rvert$, nó có $e(\operatorname{Irr}(L))$ xích tối đại, và nó là một dàn con của một dàn Boole (@cor:brk-length).
- Một ánh xạ bảo toàn thứ tự $f : P \to Q$ cho đồng cấu bảo toàn cận $f^* : J(Q) \to J(P)$, và mỗi đồng cấu bảo toàn cận đến từ đúng một ánh xạ như vậy. Ánh xạ $f$ là toàn ánh khi và chỉ khi $f^*$ là đơn ánh, và là một phép nhúng thứ tự khi và chỉ khi $f^*$ là toàn ánh (@thm:brk-maps).
- Số chiều của $J(P)$ là độ rộng của $P$ khi $P \ne \varnothing$ (@thm:brk-dimension). Vậy $\dim L = w(\operatorname{Irr}(L))$ với mọi dàn phân phối hữu hạn có ít nhất hai phần tử.
- Đa thức zeta $Z(P, m)$ đếm các đa xích có $m - 1$ hạng tử (@def:brk-zeta-polynomial). Khi có một phần tử nhỏ nhất và một phần tử lớn nhất, $Z(P, -1)$ là hàm Möbius $\mu(\hat{0}, \hat{1})$ (@prop:brk-zeta-values). Đa thức zeta của $J(P)$ là đa thức thứ tự $\Omega(P, m)$ (@prop:brk-zeta-order).
- Các cặp ghép ổn định của một bài toán lập thành một dàn phân phối theo thứ tự của những người đề nghị (@prop:brk-stable). Các phản xích cực đại của một tập sắp thứ tự hữu hạn (@prop:brk-maximum) và các phân hoạch trong một hộp (@sec:brk-three) cũng vậy.
- Số tập dưới nằm giữa $2^{w(P)}$ và $(h(P) + 1)^{w(P)}$ (@prop:brk-dedekind-bounds). Với dàn Boole $B_n$, số này là số Dedekind $D(n)$. Giá trị chính xác của nó chỉ được biết tới $n = 9$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $[m]$ | xích $1 < 2 < \dots < m$, với $[0] = \varnothing$ | @sec:brk-opening |
| $2 + 1$ | tập sắp thứ tự gồm một xích $a < b$ và một phần tử thứ ba $c$ không so sánh được với cả hai phần tử kia | @sec:brk-opening |
| $J(P)$ | dàn các tập dưới của một tập sắp thứ tự hữu hạn $P$, sắp theo quan hệ bao hàm | @sec:brk-down-sets |
| $\operatorname{Irr}(L)$ | tập sắp thứ tự gồm các phần tử bất khả quy đối với hội của một dàn $L$ | @sec:brk-down-sets |
| $\varphi(x)$ | tập các phần tử bất khả quy đối với hội nhỏ hơn hoặc bằng $x$ | @sec:brk-theorem |
| $f^*$ | ánh xạ $D \mapsto f^{-1}(D)$ từ $J(Q)$ tới $J(P)$ cho một ánh xạ bảo toàn thứ tự $f : P \to Q$ | @sec:brk-maps |
| $g(D)$ | các số phần tử của một tập dưới $D$ trong các xích của một phân hoạch thành xích | @sec:brk-dimension |
| $Z(P, m)$ | số đa xích $x_1 \le \dots \le x_{m-1}$ trong $P$, một đa thức theo $m$ | @sec:brk-zeta-polynomial |
| $a_i$ | số xích có $i$ phần tử trong một tập sắp thứ tự | @sec:brk-zeta-polynomial |
| $b_i$ | số xích có độ dài $i$ từ $\hat{0}$ tới $\hat{1}$ | @sec:brk-zeta-polynomial |
| $M(p)$, $M(r)$ | bạn ghép của một người đề nghị $p$ hoặc của một người nhận $r$ trong một cặp ghép $M$ | @sec:brk-three |
| $M \le M'$ | mỗi người đề nghị thích $M'(p)$ ít nhất bằng $M(p)$ | @sec:brk-three |
| $L(a, b)$ | dàn các phân hoạch trong hộp $a \times b$ | @sec:brk-three |
| $D(n)$ | số Dedekind, số tập dưới của $B_n$ | @sec:brk-dedekind |
| ${\uparrow} x$ | tập các phần tử $y \ge x$ | @exr:brk-meet-irreducible |
| $P^*$ | đối ngẫu của một tập sắp thứ tự $P$, với thứ tự đảo ngược | @exr:brk-dual |
| $P + Q$ | hợp rời của hai tập sắp thứ tự, không có quan hệ nào giữa chúng | @exr:brk-sum |
| $i \preccurlyeq j$ | một tiền thứ tự, tức là một quan hệ có tính phản xạ và tính bắc cầu | @exr:brk-preorders |
