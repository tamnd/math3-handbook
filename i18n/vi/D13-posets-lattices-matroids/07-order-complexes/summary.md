---
title: "Tóm tắt"
source: content/D13-posets-lattices-matroids/07-order-complexes/summary.md
source_hash: "32279acb"
translator: agent
reviewed_by: ""
---

- Một phức là một họ các tập hữu hạn chứa $\varnothing$ và đóng với phép lấy tập con. Đặc trưng Euler rút gọn $\tilde{\chi}$ của nó là tổng của $(-1)^{\dim F}$ trên mọi mặt (@def:ocx-euler). Phức $\{\varnothing\}$ có $\tilde{\chi} = -1$, một điểm có $0$, và một đơn hình có $0$.
- Một nón có $\tilde{\chi} = 0$ (@prop:ocx-cone), một phép nối có $\tilde{\chi}(\Delta * \Gamma) = -\tilde{\chi}(\Delta) \tilde{\chi}(\Gamma)$ (@prop:ocx-join), và phép dán cho $\tilde{\chi}(\Delta \cup \Gamma) + \tilde{\chi}(\Delta \cap \Gamma) = \tilde{\chi}(\Delta) + \tilde{\chi}(\Gamma)$ (@prop:ocx-gluing).
- Phức thứ tự $\Delta(P)$ có các mặt là các xích của $P$ (@def:ocx-order-complex). Định lý Hall: $\mu(s, t) = \tilde{\chi}(\Delta(s, t))$ với $s < t$ (@thm:ocx-hall). Một phần tử của $(s, t)$ so sánh được với mọi phần tử khác cho $\mu(s, t) = 0$ (@cor:ocx-cone-point).
- Tập sắp thứ tự các mặt $\mathcal{F}(\Delta)$ gồm các mặt khác rỗng (@def:ocx-face-poset). Phức thứ tự của nó, tức là phép chia trọng tâm, có cùng $\tilde{\chi}$ (@prop:ocx-subdivision). Định lý tích của D2 có dạng $\tilde{\chi}(\Delta(\overline{P \times Q})) = \tilde{\chi}(\Delta(\overline{P})) \, \tilde{\chi}(\Delta(\overline{Q}))$ (@eq:ocx-product).
- Ta có thể bỏ một phần tử có đúng một phần tử phủ trên hoặc đúng một phần tử phủ dưới mà không làm đổi $\tilde{\chi}$ (@prop:ocx-irreducible). Một tập sắp thứ tự tháo dỡ được (@def:ocx-dismantlable) có $\tilde{\chi} = 0$ (@cor:ocx-dismantlable-euler), và nó có tính chất điểm bất động (@thm:ocx-rival).
- Trong một thứ tự bóc vỏ, mỗi mặt tối đa mới gặp các mặt tối đa trước nó theo các mặt tối đa của biên của nó (@def:ocx-shellable). Các mặt mới tạo thành một đoạn $[R_j, F_j]$ (@lem:ocx-new-faces), và $\tilde{\chi} = (-1)^d$ nhân với số mặt tối đa khép kín (@prop:ocx-shelling-euler). Vậy $(-1)^d \tilde{\chi} \ge 0$ (@cor:ocx-shelling-sign).
- Trong một cách gán nhãn EL, mỗi đoạn có một xích tối đại tăng ngặt duy nhất, và từ của xích này đứng đầu một cách ngặt (@def:ocx-el-labelling). Khi đó thứ tự từ điển của các xích tối đại là một thứ tự bóc vỏ, các mặt tối đa khép kín là các xích giảm (@def:ocx-falling-chain), và $\mu(\hat{0}, \hat{1}) = (-1)^n$ nhân với số xích giảm (@thm:ocx-labelling).
- Một dàn nửa môđula hữu hạn có cách gán nhãn EL $\lambda(x, y) = \min\{a : x \vee j_a = y\}$ với một danh sách tôn trọng thứ tự gồm các phần tử bất khả quy đối với hội của nó (@thm:ocx-lattices). Với một dàn phân phối, nhãn là phần tử bất khả quy đối với hội mới, và $\mu(\hat{0}, \hat{1}) \ne 0$ chỉ với một dàn Boole (@cor:ocx-distributive). Trong $\Pi_4$ có $6$ xích giảm (@ex:ocx-pi4).
- Với $S \subseteq [n-1]$, $\beta(S) = (-1)^{|S| - 1} \mu_{P_S}(\hat{0}, \hat{1})$, và khi có một cách gán nhãn EL thì $\beta(S)$ đếm các xích tối đại có tập điểm giảm $S$ (@prop:ocx-rank-selection). Các thứ tự bóc vỏ cũng mô tả đồng điều của các phức, nhưng chương này chỉ phát biểu điều đó bằng lời.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $c_i$ | số xích có độ dài $i$ từ $s$ tới $t$ | @sec:ocx-opening |
| $\hat{0}$, $\hat{1}$ | phần tử nhỏ nhất và phần tử lớn nhất của một tập sắp thứ tự bị chặn | @sec:ocx-opening |
| $[n]$ | tập $\{1, \dots, n\}$ | @sec:ocx-opening |
| $\overline{P}$ | phần thực sự của một tập sắp thứ tự bị chặn, khi bỏ $\hat{0}$ và $\hat{1}$ | @sec:ocx-opening |
| $(s, t)$ | đoạn mở $\{x : s < x < t\}$ | @sec:ocx-opening |
| $\Delta$, $\Gamma$ | một phức, tức là một họ các tập hữu hạn đóng với phép lấy tập con | @sec:ocx-complexes |
| $f_i$ | số mặt có số chiều $i$ của một phức | @sec:ocx-complexes |
| $\dim F$ | số chiều $\lvert F \rvert - 1$ của một mặt | @sec:ocx-complexes |
| $\{\varnothing\}$ | phức có mặt duy nhất là tập rỗng | @sec:ocx-complexes |
| $2^F$ | đơn hình, gồm mọi tập con của một tập hữu hạn $F$ | @sec:ocx-complexes |
| $\langle F_1, \dots, F_m \rangle$ | phức có các mặt tối đa $F_1, \dots, F_m$ | @sec:ocx-complexes |
| $\tilde{\chi}(\Delta)$ | đặc trưng Euler rút gọn | @sec:ocx-complexes |
| $a * \Delta$ | nón có đỉnh nón $a$ trên $\Delta$ | @sec:ocx-complexes |
| $\Delta * \Gamma$ | phép nối của hai phức trên hai tập rời nhau | @sec:ocx-complexes |
| $\Delta(P)$ | phức thứ tự của một tập sắp thứ tự $P$ | @sec:ocx-hall |
| $\Delta(s, t)$ | phức thứ tự của đoạn mở $(s, t)$ | @sec:ocx-hall |
| $\mathcal{F}(\Delta)$ | tập sắp thứ tự các mặt của $\Delta$, gồm các mặt khác rỗng sắp theo quan hệ bao hàm | @sec:ocx-faces |
| $R_j$ | tập hạn chế của mặt tối đa $F_j$ trong một thứ tự bóc vỏ | @sec:ocx-shellable |
| $\lambda(x, y)$ | nhãn của một quan hệ phủ $x \lessdot y$ | @sec:ocx-labels |
| $\lambda(c)$ | từ của một xích tối đại $c$ | @sec:ocx-labels |
| $j_1, \dots, j_m$ | các phần tử bất khả quy đối với hội, theo thứ tự của một mở rộng tuyến tính | @sec:ocx-lattices |
| $j_*$ | phần tử duy nhất mà một phần tử bất khả quy đối với hội $j$ phủ | @sec:ocx-lattices |
| $P_S$ | tập sắp thứ tự chọn hạng, gồm các phần tử có hạng thuộc $S$ cùng với $\hat{0}$, $\hat{1}$ | @sec:ocx-ranks |
| $\alpha(S)$ | số xích tối đại của tập sắp thứ tự chọn hạng $P_S$ | @sec:ocx-ranks |
| $\beta(S)$ | tổng đan dấu của các số $\alpha(T)$ trên các tập con $T$ của $S$ | @sec:ocx-ranks |
| $\operatorname{Des}(c)$ | tập các điểm giảm không ngặt của từ của $c$ | @sec:ocx-ranks |
| $C_a$ | xích $0 < 1 < \dots < a$ | @exr:ocx-chains |
| $\partial_n$ | biên của đơn hình $2^{[n]}$ | @exr:ocx-boundary |
| $\operatorname{Fix}(f)$ | tập các điểm bất động của một ánh xạ $f$ | @exr:ocx-closure |
