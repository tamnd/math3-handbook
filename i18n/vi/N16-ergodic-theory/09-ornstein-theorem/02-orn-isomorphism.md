---
title: "Khi nào hai hệ là một"
source: content/N16-ergodic-theory/09-ornstein-theorem/02-orn-isomorphism.md
source_hash: "2d529ce9"
translator: agent
reviewed_by: ""
---

Trong các chương trước, hai hệ đẳng cấu nếu có một ánh xạ giữa chúng là đơn ánh sai khác các tập có độ đo không, như trong @eq:kpm-isomorphic. Sau đây là định nghĩa đầy đủ, dựa trên @def:mps-factor.

::: definition def:orn-isomorphism (Đẳng cấu)
Cho $(X, \mathcal{B}, \mu, T)$ và $(Y, \mathcal{C}, \nu, S)$ là các hệ. Một **đẳng cấu giữa các hệ** là một ánh xạ nhân tử $\varphi : X' \to Y$ thỏa mãn hai điều kiện. Nó là một song ánh từ $X'$ tới một tập $Y' \in \mathcal{C}$ với $\nu(Y') = 1$, và ánh xạ ngược $Y' \to X'$ đo được. Nếu có một ánh xạ như vậy, hai hệ là đẳng cấu.
:::

Tập $Y' = \varphi(X')$ thỏa mãn $SY' \subseteq Y'$, vì $S\varphi(x) = \varphi(Tx)$. Vậy $\varphi^{-1}$ là một đẳng cấu từ $Y$ tới $X$. Nếu $\psi : Y'' \to Z$ là một đẳng cấu khác, thì $\psi \circ \varphi$ là một đẳng cấu trên tập $\varphi^{-1}(Y'')$, mà $T$ đưa vào chính nó. Vậy “đẳng cấu” là một quan hệ tương đương. Trên các không gian chuẩn, ta không cần kiểm tra ánh xạ ngược. Giả sử một ánh xạ nhân tử $\varphi$ là đơn ánh trên $X'$. Khi đó @lem:mps-inverse cho một tập $X_1 \subseteq X'$ có độ đo $1$ sao cho $\varphi(X_1)$ đo được và $\varphi^{-1}$ đo được trên tập này. Tập $X_2 = \bigcap_{n \ge 0} T^{-n}X_1$ có độ đo $1$, và $\varphi$ là một đẳng cấu trên $X_2$.

## Các tập thay cho các điểm

Ta thường biết các tập di chuyển ra sao trước khi biết một ánh xạ giữa các điểm. Với $B \in \mathcal{B}$ gọi $[B]$ là lớp các tập của $\mathcal{B}$ chỉ khác $B$ một tập có độ đo không. Các lớp này tạo thành *đại số độ đo* $\widehat{\mathcal{B}}$, với các phép toán của tập hợp và với số $\mu$. Các phép toán được định nghĩa tốt cho đếm được tập cùng một lúc.

::: proposition prop:orn-measure-algebra (Từ các tập tới các điểm)
Cho $(X, \mathcal{B}, \mu, T)$ và $(Y, \mathcal{C}, \nu, S)$ là các hệ trên các không gian chuẩn, ergodic hay không. Cho $\Phi : \widehat{\mathcal{C}} \to \widehat{\mathcal{B}}$ là một ánh xạ tương thích với phần bù, với hợp đếm được và với độ đo, sao cho $\Phi \circ S^{-1} = T^{-1} \circ \Phi$.

1. Có một ánh xạ nhân tử $\varphi$ từ $X$ tới $Y$ với $\Phi[C] = [\varphi^{-1}C]$ cho mỗi $C \in \mathcal{C}$. Hai ánh xạ như vậy bằng nhau hầu khắp nơi.
2. Nếu $\Phi$ là toàn ánh, thì $\varphi$ là một đẳng cấu trên một tập có độ đo $1$. Ngược lại, mỗi đẳng cấu $\varphi$ cho một ánh xạ $\Phi$ là toàn ánh.
:::

Ở đây ta chứng minh phần 1. Phần 2 là @exr:orn-algebra. Mỗi điểm của $Y$ nhận một địa chỉ gồm các số không và số một, và ta đọc địa chỉ của $\varphi(x)$ từ các tập chứa $x$.

::: proof
Theo @def:mps-standard có các tập $C_1, C_2, \dots$ trong $\mathcal{C}$ sinh ra $\mathcal{C}$ và tách các điểm của $Y$. Cho $\kappa : Y \to \{0, 1\}^{\mathbb{N}}$ là ánh xạ có các tọa độ $1_{C_1}(y), 1_{C_2}(y), \dots$. Ánh xạ này là đơn ánh và đo được. Theo @lem:mps-inverse có một tập $Y_1$ với $\nu(Y_1) = 1$ sao cho $\kappa(Y_1)$ là một tập Borel và $\kappa^{-1}$ đo được trên tập đó.

Chọn các tập $B_i$ trong các lớp $\Phi[C_i]$, và cho $\psi(x)$ có các tọa độ $1_{B_i}(x)$. Cố định hữu hạn chỉ số $i$, và với mỗi chỉ số chọn $C_i$ hoặc phần bù của nó. Giao của các tập này và giao tương ứng của các $B_i$ có cùng độ đo, vì $\Phi$ tương thích với các phép toán và với độ đo. Vậy $\kappa_*\nu$ và $\psi_*\mu$ bằng nhau trên các tập trụ của $\{0, 1\}^{\mathbb{N}}$, nên chúng bằng nhau theo @thm:salg-uniqueness. Do đó $\psi(x) \in \kappa(Y_1)$ với hầu mọi $x$. Trên tập các $x$ này đặt $\varphi = \kappa^{-1} \circ \psi$, và cho $\varphi$ là hằng ở ngoài tập đó.

*Các tập.* Với hầu mọi $x$, ta có $\varphi(x) \in C_i$ khi và chỉ khi $x \in B_i$. Vậy $[\varphi^{-1}C_i] = \Phi[C_i]$. Các tập $C$ với $[\varphi^{-1}C] = \Phi[C]$ tạo thành một σ-đại số chứa các $C_i$, nên σ-đại số này là $\mathcal{C}$. Nói riêng, $\varphi_*\mu = \nu$.

*Các ánh xạ.* Với mỗi $i$, lớp của $(\varphi \circ T)^{-1}C_i$ là $T^{-1}\Phi[C_i]$, và lớp của $(S \circ \varphi)^{-1}C_i$ là $\Phi[S^{-1}C_i]$. Hai lớp này bằng nhau theo giả thiết. Vậy ở ngoài một tập có độ đo không, các điểm $\varphi(Tx)$ và $S\varphi(x)$ nằm trong cùng các tập $C_i$, với mọi $i$. Vì các tập này tách các điểm, ta có $\varphi(Tx) = S\varphi(x)$ hầu khắp nơi. Theo đoạn văn sau @def:mps-factor, $\varphi$ là một ánh xạ nhân tử trên một tập $X'$ có độ đo $1$. Nếu $\varphi'$ là một ánh xạ khác ứng với $\Phi$, thì cũng lập luận đó với các tập $\varphi^{-1}C_i$ và $\varphi'^{-1}C_i$ cho $\varphi = \varphi'$ hầu khắp nơi.
:::

## Các bất biến cho tới nay

Một bất biến là một tính chất hoặc một số mà các hệ đẳng cấu có chung. Mỗi khái niệm chỉ dùng các tập, các độ đo và $T^{-1}$ là một bất biến. Sau đây là danh sách cho tới nay.

- Tính ergodic, tính trộn thuộc mỗi loại (@thm:wmx-forms), và toán tử $U_T$ sai khác các ánh xạ unita (@thm:kpm-lebesgue). Chúng phân biệt các phép quay với các phép dịch Bernoulli, nhưng không phân biệt hai phép dịch Bernoulli.
- Các trị riêng. Chúng quyết định tất cả với các hệ ergodic có phổ rời rạc, theo @thm:kpm-halmos-von-neumann, và không nói gì về các phép dịch Bernoulli.
- Entropy (@prop:kse-invariant). Nó bằng $0$ với mỗi phép quay. Với các phép dịch Bernoulli hai phía có hữu hạn ký hiệu, chương này chứng minh, từ một bổ đề được phát biểu không chứng minh, rằng nó quyết định tất cả.

## Ánh xạ thợ làm bánh là một đồng xu

Ánh xạ thợ làm bánh là $B(x, y) = (2x - d, \frac{y + d}{2})$ với $d = \lfloor 2x \rfloor$ trên hình vuông $[0, 1)^2$. Theo @prop:mps-baker nó là mở rộng tự nhiên của ánh xạ nhân đôi.

::: proposition prop:orn-baker (Ánh xạ thợ làm bánh như một phép dịch)
Ánh xạ thợ làm bánh với độ đo diện tích $m$ đẳng cấu với phép dịch của $(\frac12, \frac12)$.
:::

::: proof
Với $z \in \{0, 1\}^{\mathbb{Z}}$ gọi $\varphi(z)$ là điểm có các tọa độ $\sum_{i \ge 0} z_i 2^{-i-1}$ và $\sum_{i \ge 1} z_{-i} 2^{-i}$. Gọi $Z'$ là tập các $z$ không là hằng $1$ kể từ một vị trí nào đó trở đi, và cũng không là hằng $1$ cho tới một vị trí nào đó. Phần bù của nó là một hợp đếm được các tập có độ đo không, và $\sigma Z' = Z'$. Mỗi số trong $[0, 1)$ có đúng một khai triển nhị phân không kết thúc bằng toàn số một. Vậy $\varphi$ là một song ánh từ $Z'$ tới $[0, 1)^2$, và ánh xạ ngược cho các chữ số, vốn là các hàm đo được. Hai tọa độ của $\varphi$ độc lập, vì chúng dùng các ký hiệu khác nhau. Mỗi tọa độ có phân phối đều theo @thm:fub-binary-digits. Vậy $\varphi$ biến độ đo của phép dịch thành $m$.

Đặt $(x, y) = \varphi(z)$. Khi đó $\lfloor 2x \rfloor = z_0$. Các chữ số của $2x - z_0$ là $z_1, z_2, \dots$, và các chữ số của $\frac{y + z_0}{2}$ là $z_0, z_{-1}, z_{-2}, \dots$. Đây là các chữ số của $\varphi(\sigma z)$, vì $(\sigma z)_i = z_{i+1}$. Vậy $B\varphi(z) = \varphi(\sigma z)$.
:::

Trong @fig:orn-baker điểm có $x = 0.1011_2 = \frac{11}{16}$ và $y = 0.011_2 = \frac38$. Ảnh của nó là $(\frac38, \frac{11}{16})$.

::: figure fig:orn-baker {fig=n16-orn-baker width=0.95}
Một điểm của hình vuông như một dãy. Các chữ số của $x$ là các ký hiệu từ vị trí $0$ trở đi, và các chữ số của $y$ là các ký hiệu trước đó, đọc ngược. Ánh xạ thợ làm bánh chỉ di chuyển dấu mốc giữa chúng.
:::

Cả hai chiều của thời gian đều quan trọng. Các phép dịch một phía của các phân phối trong @sec:orn-opening cũng có cùng entropy, nhưng chúng không đẳng cấu. Mỗi điểm có $4$ nghịch ảnh dưới phép dịch thứ nhất và $5$ nghịch ảnh dưới phép dịch thứ hai (@exr:orn-one-sided). Vậy các định lý của chương này nói về các hệ khả nghịch.

::: check chk:orn-isomorphism
1. Ánh xạ thợ làm bánh có đẳng cấu với ánh xạ ngược của nó không?
2. Vì sao chứng minh của @prop:orn-measure-algebra dùng đếm được tập $C_i$ mà không dùng mọi tập của $\mathcal{C}$?
3. Cho $\varphi$ là một ánh xạ nhân tử từ phép dịch của $(\frac12, \frac12)$ tới chính nó. Có phải $\varphi$ nhất thiết là một đẳng cấu? Hãy nghĩ tới $\varphi(z)_i = z_i + z_{i+1} \bmod 2$.
:::
