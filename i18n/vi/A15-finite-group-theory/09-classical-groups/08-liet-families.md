---
title: "Các họ nhóm kiểu Lie"
source: content/A15-finite-group-theory/09-classical-groups/08-liet-families.md
source_hash: "afdd7033"
translator: agent
reviewed_by: ""
---

Ta xem xét các cờ của một nhóm cổ điển, rồi xem xét tất cả các họ.

## Các cờ đẳng hướng và các khung

Trong Chương 8, một cờ đầy đủ của $\mathbb{F}_q^n$ là một dây chuyền có đúng một không gian con với mỗi số chiều $1, \dots, n - 1$. Nếu có một dạng, ta chỉ dùng các không gian con hoàn toàn đẳng hướng. Cho $V$ là một không gian có số chiều $2m$ trên $\mathbb{F}_q$ với một dạng thay phiên không suy biến. Một *cờ đẳng hướng đầy đủ* là một dây chuyền $T_1 \subset T_2 \subset \cdots \subset T_m$ các không gian con hoàn toàn đẳng hướng với $\dim T_i = i$.

Cho $(e_1, f_1), \dots, (e_m, f_m)$ là các cặp hyperbolic đôi một trực giao. Tập gồm $2m$ điểm $\langle e_i \rangle, \langle f_i \rangle$ là một *khung đẳng hướng (isotropic frame)*, xem @fig:liet-frame. Một cờ *thuộc* khung nếu mỗi không gian con của cờ được sinh bởi các điểm của khung.

::: proposition prop:liet-flags (Các cờ của nhóm symplectic) {lean="none: không có trong Mathlib"}
Cho $G = \mathrm{Sp}_{2m}(q)$, trong đó $q$ là một lũy thừa của số nguyên tố $p$.

1. $G$ bắc cầu trên các cờ đẳng hướng đầy đủ, và số các cờ này là $\prod_{i=1}^m\dfrac{q^{2i} - 1}{q - 1}$.
2. Nhóm con ổn định của một cờ như thế có cấp $q^{m^2}(q - 1)^m$. Nó có một nhóm con chuẩn tắc cấp $q^{m^2}$, và nhóm con này là một $p$-nhóm con Sylow của $G$. Mỗi $p$-nhóm con của $G$ giữ cố định một cờ đẳng hướng đầy đủ.
3. Các phần tử của $G$ giữ nguyên một khung hoán vị $2m$ điểm của khung, và các hoán vị này tạo thành một nhóm $W$ cấp $2^mm!$. Nhóm này chính quy trên các cờ thuộc khung.
:::

::: proof
Với phần 1, @cor:liet-witt chuyển $T_m$ tới mọi không gian con hoàn toàn đẳng hướng khác có số chiều $m$. Nhóm con ổn định của $T_m$ cảm sinh $\mathrm{GL}(T_m)$, và nhóm này bắc cầu trên các cờ đầy đủ của $T_m$. Để tính số cờ, trước hết ta có $(q^{2m} - 1)/(q - 1)$ điểm $T_1$. Các $T_i$ còn lại thỏa mãn $T_1 \subset T_i \subset T_1^\perp$. Chúng cho một cờ đẳng hướng đầy đủ của $T_1^\perp/T_1$, một không gian có số chiều $2m - 2$ với một dạng thay phiên không suy biến. Ta dùng quy nạp.

Với phần 2, ta chia $|G|$ trong @thm:liet-orders cho số cờ. Một phần tử của nhóm con ổn định tác động lên mỗi $T_i/T_{i-1}$ như một vô hướng. Điều này cho một đồng cấu vào $(\mathbb{F}_q^\times)^m$. Nó là toàn ánh, nhờ các ánh xạ $e_i \mapsto a_ie_i$, $f_i \mapsto a_i^{-1}f_i$ và cờ với $T_i = \langle e_1, \dots, e_i \rangle$. Vậy hạt nhân có cấp $q^{m^2}$, đúng bằng lũy thừa lớn nhất của $p$ là ước của $|G|$. Theo @thm:syl-second, mỗi $p$-nhóm con nằm trong một nhóm con liên hợp của hạt nhân.

Với phần 3, trong khung, $\langle e_i \rangle$ và $\langle f_i \rangle$ không thẳng hàng, còn mọi cặp khác đều thẳng hàng. Vậy $m$ cặp này được hoán vị, và có nhiều nhất $2^mm!$ hoán vị. Tất cả các hoán vị ấy đều xuất hiện: ta hoán vị các chỉ số, và dùng các ánh xạ với $e_i \mapsto f_i$, $f_i \mapsto -e_i$ giữ cố định các vectơ cơ sở còn lại. Một cờ của khung là một dãy $m$ điểm lấy từ các cặp khác nhau. Có $2m(2m - 2) \cdots 2 = 2^mm!$ cờ như thế, và với hai cờ bất kỳ trong số đó, có đúng một phần tử của $W$ chuyển cờ thứ nhất tới cờ thứ hai.
:::

::: figure fig:liet-frame {fig=a15-liet-frame width=0.55}
Khung của $\mathrm{Sp}_4(q)$. Các điểm đặc là bốn điểm của khung, và các điểm rỗng là bốn mặt phẳng hoàn toàn đẳng hướng của nó. Mỗi cạnh là một cờ. Cạnh được đánh dấu là cờ $\langle e_1 \rangle \subset \langle e_1, e_2 \rangle$. Các đường nét đứt là trục của hai phép phản xạ chuyển cạnh này tới hai cạnh bên cạnh nó.
:::

::: example ex:liet-octagon (Hình bát giác)
Với $m = 2$, khung có bốn điểm và bốn mặt phẳng $\langle e_1, e_2 \rangle$, $\langle e_2, f_1 \rangle$, $\langle f_1, f_2 \rangle$, $\langle f_2, e_1 \rangle$. Chúng là tám đỉnh của một hình bát giác, và tám cờ là các cạnh của nó. Nhóm $W$ có cấp 8. Nó gồm các phép đối xứng của hình bát giác biến điểm thành điểm, nên nó là $D_4$. Hai phép phản xạ sinh ra nó: phép đổi chỗ $e_1$ và $e_2$, cùng với $f_1$ và $f_2$, và phép đổi chỗ $\langle e_2 \rangle$ và $\langle f_2 \rangle$.
:::

Với $\mathrm{SL}_n(q)$, một khung có $n$ điểm, $W$ là $S_n$, và có $\prod_{i=1}^n(q^i - 1)/(q - 1)$ cờ đầy đủ (@cor:pslq-flag-count). Trong cả hai tích, các nhân tử là $1 + q + \cdots + q^{d-1}$, trong đó $d$ là $2, \dots, n$ với $\mathrm{SL}_n(q)$ và là $2, 4, \dots, 2m$ với $\mathrm{Sp}_{2m}(q)$. Với $q = 1$, chúng cho $n!$ và $2^mm!$, tức là cấp của $W$.

Mọi nhóm kiểu Lie đều theo khuôn mẫu này. Trong A9, nhóm $W$ được gọi là nhóm Weyl, và ở đó nó đến từ một đại số Lie. A11, A26 và G25 phát triển lý thuyết tổng quát. Ở đó, nhóm con ổn định của một cờ đầy đủ là một nhóm con Borel, và các nhóm con ổn định của các cờ nhỏ hơn là các nhóm con parabolic. Một cặp BN (BN-pair) mô tả nhóm bằng một nhóm con Borel và $W$, còn building là hình học của tất cả các cờ.

## Danh sách

Năm 1955, Chevalley tìm ra một cách dựng chung cho mọi kiểu đại số Lie đơn trên trường số phức [@chevalley1955c]. Với mỗi kiểu và mỗi trường hữu hạn, cách dựng này cho một nhóm. Các kiểu là $A_m, B_m, C_m, D_m$, dẫn tới các nhóm cổ điển, và $E_6, E_7, E_8, F_4, G_2$. Các nhóm unita không thuộc loại này, nhưng có một cách dựng thứ hai. Cho $\sigma$ là tự đẳng cấu $g \mapsto (\bar g^{T})^{-1}$ của $\mathrm{SL}_n(q^2)$. Các phần tử với $\sigma(g) = g$ là các ma trận của $\mathrm{SU}_n(q)$ trong một cơ sở trực chuẩn. Trong các nhóm khác, Steinberg cũng lấy các phần tử được giữ cố định bởi một tự đẳng cấu *xoắn* như thế [@steinberg1959a]. Một kiểu xoắn (twisted type) có một số đứng trước, cho biết cấp của phép đối xứng, ví dụ ${}^2A_m$. Suzuki [@suzuki1960] và Ree [@ree1961; @ree1961a] tìm ra các họ cuối cùng, ${}^2B_2$, ${}^2G_2$ và ${}^2F_4$. Chúng chỉ tồn tại trên các trường có $2^{2k+1}$ hoặc $3^{2k+1}$ phần tử.

Một **nhóm kiểu Lie** là một nhóm có được từ một trong các cách dựng này trên một trường hữu hạn. Ta cũng dùng tên này cho nhóm con hoán tử của nó và cho các nhóm thương theo các nhóm con nằm trong tâm. Trong bảng, mỗi kiểu có một nhóm đơn, và @fig:liet-families cho thấy các kiểu.

::: theorem thm:liet-table (Các nhóm đơn kiểu Lie) {lean="none: được phát biểu mà không chứng minh, và không có trong Mathlib"}
Cho $q$ là một lũy thừa của một số nguyên tố. Các nhóm trong bảng là các nhóm đơn không abel có cấp đã cho, trừ tám nhóm trong danh sách ở dưới bảng. Ở đây $\mathrm{P}\Omega$ là nhóm con hoán tử của nhóm trực giao modulo các vô hướng của nó.

| kiểu | nhóm | cấp nhân với $c$ | $c$ |
| --- | --- | --- | --- |
| $A_m$, $m \ge 1$ | $\mathrm{PSL}_{m+1}(q)$ | $q^{m(m+1)/2}\prod_{i=2}^{m+1}(q^i - 1)$ | $\gcd(m + 1, q - 1)$ |
| ${}^2A_m$, $m \ge 2$ | $\mathrm{PSU}_{m+1}(q)$ | $q^{m(m+1)/2}\prod_{i=2}^{m+1}(q^i - (-1)^i)$ | $\gcd(m + 1, q + 1)$ |
| $B_m$, $m \ge 3$, $q$ lẻ | $\mathrm{P}\Omega_{2m+1}(q)$ | $q^{m^2}\prod_{i=1}^m(q^{2i} - 1)$ | $2$ |
| $C_m$, $m \ge 2$ | $\mathrm{PSp}_{2m}(q)$ | $q^{m^2}\prod_{i=1}^m(q^{2i} - 1)$ | $\gcd(2, q - 1)$ |
| $D_m$, $m \ge 4$ | $\mathrm{P}\Omega_{2m}^+(q)$ | $q^{m(m-1)}(q^m - 1)\prod_{i=1}^{m-1}(q^{2i} - 1)$ | $\gcd(4, q^m - 1)$ |
| ${}^2D_m$, $m \ge 4$ | $\mathrm{P}\Omega_{2m}^-(q)$ | $q^{m(m-1)}(q^m + 1)\prod_{i=1}^{m-1}(q^{2i} - 1)$ | $\gcd(4, q^m + 1)$ |
| ${}^3D_4$ | | $q^{12}(q^8 + q^4 + 1)(q^6 - 1)(q^2 - 1)$ | $1$ |
| $G_2$ | | $q^6(q^6 - 1)(q^2 - 1)$ | $1$ |
| $F_4$ | | $q^{24}(q^{12} - 1)(q^8 - 1)(q^6 - 1)(q^2 - 1)$ | $1$ |
| $E_6$ | | $q^{36}(q^{12} - 1)(q^9 - 1)(q^8 - 1)(q^6 - 1)(q^5 - 1)(q^2 - 1)$ | $\gcd(3, q - 1)$ |
| ${}^2E_6$ | | $q^{36}(q^{12} - 1)(q^9 + 1)(q^8 - 1)(q^6 - 1)(q^5 + 1)(q^2 - 1)$ | $\gcd(3, q + 1)$ |
| $E_7$ | | $q^{63}\prod(q^d - 1)$, $d = 2, 6, 8, 10, 12, 14, 18$ | $\gcd(2, q - 1)$ |
| $E_8$ | | $q^{120}\prod(q^d - 1)$, $d = 2, 8, 12, 14, 18, 20, 24, 30$ | $1$ |
| ${}^2B_2$, $q = 2^{2k+1}$ | $\mathrm{Sz}(q)$ | $q^2(q^2 + 1)(q - 1)$ | $1$ |
| ${}^2G_2$, $q = 3^{2k+1}$ | | $q^3(q^3 + 1)(q - 1)$ | $1$ |
| ${}^2F_4$, $q = 2^{2k+1}$ | | $q^{12}(q^6 + 1)(q^4 - 1)(q^3 + 1)(q - 1)$ | $1$ |

Các ngoại lệ như sau.

- $\mathrm{PSL}_2(2)$, $\mathrm{PSL}_2(3)$, $\mathrm{PSU}_3(2)$ và ${}^2B_2(2)$ giải được.
- $\mathrm{PSp}_4(2)$, $G_2(2)$ và ${}^2F_4(2)$ có nhóm con hoán tử là nhóm đơn và có chỉ số 2.
- ${}^2G_2(3)$ có nhóm con hoán tử là nhóm đơn và có chỉ số 3.
:::

Ta đã chứng minh định lý cho $A_m$ trong Chương 8, còn các Mục 9.5 và 9.6 chứng minh nó cho $C_m$ và ${}^2A_m$. Phần còn lại ta chỉ phát biểu. Tập bài giảng của Steinberg [@steinberg2016] có một chứng minh chung cho tất cả các họ, và [@malletesterman2011] suy ra các cấp từ lý thuyết các nhóm đại số.

Nhóm con hoán tử của ${}^2F_4(2)$ là nhóm đơn, có cấp $17971200$ và được gọi là *nhóm Tits (Tits group)* [@tits1964]. Nó không thuộc họ nào. Nhóm con hoán tử của $G_2(2)$ là $\mathrm{PSU}_3(3)$, và nhóm con hoán tử của ${}^2G_2(3)$ là $\mathrm{PSL}_2(8)$ [@steinberg2016].

Một số nhóm nhỏ xuất hiện hai lần. Ta đã biết $\mathrm{PSL}_2(4) \cong \mathrm{PSL}_2(5) \cong A_5$, $\mathrm{PSL}_2(9) \cong A_6$ (@thm:pslq-isomorphisms), $\mathrm{PSL}_2(7) \cong \mathrm{PSL}_3(2)$ (@thm:pslq-168) và $\mathrm{PSL}_4(2) \cong A_8$. Ta chỉ phát biểu $\mathrm{PSp}_4(3) \cong \mathrm{PSU}_4(2)$, xem [@wilson2009]. Các điều kiện đối với $m$ tránh việc lặp lại: $\mathrm{P}\Omega_5(q)$ và $\mathrm{P}\Omega_6^\pm(q)$ có các kiểu $C_2$, $A_3$ và ${}^2A_3$. Với $q$ lẻ và $m \ge 3$, các nhóm kiểu $B_m$ và $C_m$ có cùng cấp nhưng không đẳng cấu với nhau [@steinberg2016].

::: figure fig:liet-families {fig=a15-liet-families width=0.95}
Các họ nhóm đơn kiểu Lie. Hàng trên: các kiểu trong bài báo năm 1955 của Chevalley. Bên dưới: các kiểu xoắn, mỗi kiểu nằm dưới kiểu sinh ra nó và có ghi năm của bài báo.
:::

Mỗi nhóm đơn hữu hạn là một nhóm cyclic cấp nguyên tố, một nhóm $A_n$, một nhóm thuộc các họ này, nhóm Tits, hoặc một trong 26 nhóm khác. Đó là định lý phân loại các nhóm đơn hữu hạn, chủ đề của Chương 11 và của A24.

::: check chk:liet-families
1. Không gian của $\mathrm{Sp}_4(2)$ có bao nhiêu cờ đẳng hướng đầy đủ? So sánh với hình của Mục 9.1.
2. Cấp của ${}^2B_2(8)$ là bao nhiêu? Nó có chia hết cho 3 không?
3. Những số $d$ nào ứng với $G_2$, và bạn chờ đợi nhóm $W$ của nó có cấp bao nhiêu?
:::
