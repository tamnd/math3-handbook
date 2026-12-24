---
title: "Định lý"
source: content/T3-analytic-number-theory/11-bombieri-vinogradov/04-anbv-theorem.md
source_hash: "964b814a"
translator: agent
reviewed_by: ""
---

Mọi phần đã sẵn sàng. Các dẫn tử được chia vào các miền, và mỗi miền có công cụ của mình.

::: theorem thm:anbv-bombieri-vinogradov (Bombieri và Vinogradov)
Cho $A > 0$ và $B = A + 5$. Với mọi $x \ge 3$ và mọi $Q \le \sqrt x \, (\log x)^{-B}$
$$ \sum_{q \le Q} \ \max_{y \le x} \ \max_{\gcd(a, q) = 1} \Big| \psi(y; q, a) - \frac{y}{\varphi(q)} \Big| = O_A\Big( \frac{x}{(\log x)^A} \Big) . $$ {#eq:anbv-bombieri-vinogradov}
Hằng số chỉ phụ thuộc vào $A$, và chứng minh này không cho cách nào để tính nó.
:::

Đây là [[bombieri-vinogradov-theorem|**định lý Bombieri-Vinogradov**]]. Nó đạt tới cùng $Q$ như giả thuyết Riemann tổng quát, sai khác lũy thừa của lôgarit.

::: proof
Đặt $L = \log x$, $R_1 = L^{A + 5}$ và cho $1 \le Q \le \sqrt x \, L^{-B}$. Vế trái là tổng của $E^*(x, q)$. Ta xuất phát từ @eq:anbv-collected và chặn các tổng bên trong ở đó bằng phần thứ ba của @lem:anbv-phi-sum, với cận không vượt quá $\frac{C(1 + L)}{\varphi(r)}$. Có ba đóng góp.

*Bước 1: chi phí của phép rút gọn.* Chi phí này là $2 Q L^2 \le 2 \sqrt x \, L^2 = O_A(x L^{-A})$.

*Bước 2: các dẫn tử nhỏ.* Đây là các $r \le R_1$, kể cả phần chính $r = 1$. Có nhiều nhất $\varphi(r)$ đặc trưng nguyên thủy modulo $r$, và mỗi đặc trưng có trọng số $\frac{C(1 + L)}{\varphi(r)}$. Theo @lem:anbv-small-conductors với $D = A + 5$, đóng góp này không vượt quá $R_1 \cdot C(1 + L) \cdot O_A\big( x e^{-\frac\kappa2 \sqrt L} \big) = O_A\big( x L^{A + 6} e^{-\frac\kappa2 \sqrt L} \big) = O_A(x L^{-A})$.

*Bước 3: các dẫn tử lớn.* Phần còn lại là $R_1 < r \le Q$. Ta cắt nó thành các khối $R < r \le 2R$ với $R = 2^i R_1 < Q$. Trong một khối, $\frac{1}{\varphi(r)} \le \frac1R \cdot \frac{r}{\varphi(r)}$. Vậy khối này đóng góp nhiều nhất
$$ \frac{C(1 + L)}{R} \sum_{r \le 2R} \frac{r}{\varphi(r)} {\sum_{\chi \bmod r}}^{\!\!*} \, \max_{y \le x} |\psi(y, \chi)| = O\Big( L^5 \Big( \frac xR + x^{5/6} + x^{1/2} R \Big) \Big) $$
theo @thm:anbv-vaughan-mean với $\lfloor 2R \rfloor$ thay cho $Q$. Bây giờ cộng các khối lại. Các số $\frac1R$ và $R$ lập thành các cấp số nhân với tổng không vượt quá $\frac{2}{R_1}$ và $2Q$. Số các khối là $O(L)$. Các dẫn tử lớn đóng góp
$$ O\Big( \frac{x L^5}{R_1} + x^{5/6} L^6 + x^{1/2} Q L^5 \Big) . $$ {#eq:anbv-large-conductors}
Số hạng thứ nhất là $x L^{-A}$ theo cách chọn $R_1$. Số hạng thứ hai là $O_A(x L^{-A})$. Số hạng thứ ba không vượt quá $x L^{5 - B} = x L^{-A}$ theo cách chọn $B$.
:::

@fig:anbv-ranges cho thấy mỗi phần của chứng minh có tác dụng ở đâu. Số hạng thứ ba của @eq:anbv-large-conductors chặn ta lại ở $\sqrt x$. Nó đến từ số hạng $Q^2$ trong sàng lớn, và số hạng này đếm các đặc trưng, sai khác một hằng số. Với $Q > \sqrt x$, số hạng $Q^2$ lớn hơn độ dài $x$ của tổng, và sàng lớn không được lợi gì từ độ dài này. Số hạng thứ nhất chặn ta lại ở đầu kia: nó chỉ tốt khi $r$ lớn hơn một lũy thừa của $\log x$. Vậy sàng lớn cần được giúp đỡ với các dẫn tử nhỏ.

::: figure fig:anbv-ranges {fig=t3-anbv-ranges width=0.95}
Các dẫn tử $r$ trên thang lôgarit, và công cụ cho mỗi miền: Siegel và Walfisz tới $(\log x)^{A + 5}$, rồi định lý giá trị trung bình với $U = x^{1/3}$ và với $U = x^{2/3} r^{-1}$. Vượt quá $\sqrt x$, cận này kém hơn cận tầm thường.
:::

## Những gì tính được

Các hằng số trong Bước 1 và Bước 3 không phụ thuộc vào gì khác ngoài $A$, và ta có thể tính chúng từ các chứng minh. Trong Bước 2, ta đã dùng @thm:ansg-siegel-walfisz cho các môđun tới một lũy thừa của lôgarit có số mũ lớn hơn 5. Ở đó hằng số đến từ định lý Siegel, và chứng minh của định lý này không cho cách nào để tính nó. Vậy với $x$ và $Q$ cho trước, định lý không cho con số nào.

::: remark rem:anbv-effective (Một dạng hữu hiệu)
Trở ngại là nhiều nhất một môđun. Theo @thm:anzr-page, có nhiều nhất một đặc trưng nguyên thủy $\chi_1$ có môđun $r_1 \le R_1$ và có một không điểm thực $\beta_1 > 1 - \frac{c}{2 \log R_1}$. Nếu ta bỏ đi mọi $q$ là bội của $r_1$, thì trong Bước 2 không xuất hiện $\chi_1$, cũng không xuất hiện môđun nào có $\chi_1$. Với các $r \le R_1$ khác, ta dùng @thm:ansg-exceptional. Một không điểm ngoại lệ ở đó thỏa mãn $\beta \le 1 - \frac{c}{2 \log R_1}$, và số hạng của nó không vượt quá $\frac{x^\beta}{\beta} = O\big( x \exp(-\frac{cL}{2 \log R_1}) \big)$. Số hạng này là $O_{A,N}(x L^{-N})$ với mọi $N$, với một hằng số tính được. Vậy định lý, khi bỏ các bội của $r_1$, là hữu hiệu.
:::

::: pitfall pit:anbv-empty-range
Định lý nói về các $x$ lớn. Với $A = 1$ ta có $B = 6$. Với $x = 10^6$, điều này cho $(\log x)^6 = 6.95 \cdot 10^6$, còn $\sqrt x$ chỉ là 1000. Khi đó không có $q$ nào thỏa mãn điều kiện. Số $x > 3$ đầu tiên có miền khác rỗng vào khoảng $9 \cdot 10^{19}$. Bảng với $x = 10^6$ không minh họa định lý. Nó cho thấy sự thật tốt hơn chứng minh rất nhiều.
:::

Người ta biết một $B$ nhỏ hơn, chẳng hạn $B = A + \frac72$ [@vaughan1975], nhưng trong các ứng dụng của chương này, giá trị của $B$ không quan trọng. Số mũ $\frac12$ của $x$ mới quan trọng.

::: check chk:anbv-theorem
1. Định lý với $A = 3$ cho $B$ nào? Với $x = e^{400}$, nó đúng tới $Q$ nào, viết thành một lũy thừa của $e$?
2. Vì sao ta không thể lấy $R_1 = 1$ và bỏ Bước 2?
3. Cho $x \ge 3$ và $Q \le \sqrt x (\log x)^{-6}$. Có nhiều nhất bao nhiêu môđun $q \in (\frac Q2, Q]$ có thể có $E^*(x, q) > \frac{x}{Q \sqrt{\log x}}$, sai khác một hằng số?
:::
