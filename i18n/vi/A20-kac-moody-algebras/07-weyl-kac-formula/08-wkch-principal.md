---
title: "Sự chuyên biệt hóa chính"
source: content/A20-kac-moody-algebras/07-weyl-kac-formula/08-wkch-principal.md
source_hash: "50af1eb2"
translator: agent
reviewed_by: ""
---

Đặt $e^{-\alpha_i} = q$ với mọi $i$. Đặc trưng trở thành một chuỗi lũy thừa theo một biến, và công thức biến chuỗi đó thành một tích trên các nghiệm của ma trận chuyển vị.

## Chuyên biệt hóa một đặc trưng

Với $\beta = \sum_i k_i \alpha_i \in Q_+$, chiều cao là $\operatorname{ht}\beta = \sum_i k_i$. Mỗi chiều cao chỉ có hữu hạn $\beta$ đạt tới. Vậy với mỗi họ số nguyên $(c_\beta)_{\beta \in Q_+}$, ta có thể đặt
$$ F\Big(\sum_{\beta \in Q_+} c_\beta e^{-\beta}\Big) = \sum_{\beta \in Q_+} c_\beta\, q^{\operatorname{ht}\beta} . $$
Hệ số của $q^k$ là tổng của các $c_\beta$ có $\operatorname{ht}\beta = k$, và đây là một tổng hữu hạn. Vậy $F$ được xác định trên mọi chuỗi như vậy, dù có vô hạn $\beta$ xuất hiện. Chiều cao có tính cộng, và mỗi hệ số của một tích là một tổng hữu hạn (@sec:wkch-algebra), nên $F$ là một đồng cấu vành vào $\mathbb{Z}[\![q]\!]$. Với $\Lambda \in P_+$, **sự chuyên biệt hóa chính** của $\operatorname{ch} L(\Lambda)$ là
$$ F_\Lambda(q) = F\big(e^{-\Lambda} \operatorname{ch} L(\Lambda)\big) = \sum_{k \ge 0} \Big( \sum_{\operatorname{ht}\beta = k} \dim L(\Lambda)_{\Lambda - \beta} \Big) q^k . $$
Hệ số của $q^k$ là số chiều của tổng các không gian trọng có độ sâu $k$. @fig:wkch-principal vẽ các tổng này cho $\widehat{\mathfrak{sl}}_2$ và $\Lambda_0$.

::: figure fig:wkch-principal {fig=a20-wkch-principal width=0.6}
Số chiều của các không gian trọng $L(\Lambda_0)_{\Lambda_0 - a\alpha_0 - b\alpha_1}$ của $\widehat{\mathfrak{sl}}_2$, tại các điểm $(a, b)$. Các đường kẻ tách các đường chéo $a + b = k$. Số in màu ở đầu dưới của mỗi đường chéo là tổng các số chiều trên đường chéo đó, và tổng này là hệ số của $q^k$ trong $F_{\Lambda_0}$: $1, 1, 1, 2, 2, 3, 4, 5, 6$ với $k \le 8$.
:::

## Ma trận chuyển vị

Ma trận $A^T$ có thể hiện $(\mathfrak{h}^*, \Pi^\vee, \Pi)$: các nghiệm đơn của nó là các $\alpha_i^\vee \in \mathfrak{h} = (\mathfrak{h}^*)^*$, và các đối nghiệm đơn của nó là các $\alpha_i$. Các phần tử của ma trận khớp với các phần tử của $A^T$, vì $\langle \alpha_j^\vee, \alpha_i \rangle = a_{ji}$. Cho $\Delta^\vee_+$ là tập các nghiệm dương của $\mathfrak{g}(A^T)$, với các bội $\operatorname{mult}\gamma$. Nếu $A = DB$ như trong @def:gcmx-symmetrizable, thì $A^T = D^{-1}(DBD)$, nên $A^T$ cũng đối xứng hóa được.

Các phép phản xạ đơn của $A^T$ tác động lên $\mathfrak{h}$ bởi $s_i(h) = h - \langle \alpha_i, h \rangle \alpha_i^\vee$. Vậy $\langle r_i\lambda, h \rangle = \langle \lambda, s_i h \rangle$ với $\lambda \in \mathfrak{h}^*$ và $h \in \mathfrak{h}$. Do đó $w \mapsto w^\vee$, ánh xạ sao cho $\langle w\lambda, h \rangle = \langle \lambda, (w^\vee)^{-1} h \rangle$, là một đẳng cấu từ $W$ lên nhóm Weyl của $A^T$. Nó gửi các phần tử sinh $r_i$ đến các phần tử sinh $s_i$, nên nó giữ nguyên độ dài, và $\varepsilon(w^\vee) = \varepsilon(w)$.

Chọn $\rho^\vee \in \mathfrak{h}$ sao cho $\langle \alpha_i, \rho^\vee \rangle = 1$ với mọi $i$. Nó là một vectơ Weyl của $A^T$, và $\operatorname{ht}\beta = \langle \beta, \rho^\vee \rangle$ với $\beta \in Q$.

::: proposition prop:wkch-principal (Sự chuyên biệt hóa chính) {lean="none: planned for Math3/A20/Ch07Character.lean, which is not written yet"}
Cho $A$ đối xứng hóa được và $\Lambda \in P_+$. Khi đó
$$ F_\Lambda(q) = \prod_{\gamma \in \Delta^\vee_+} \left( \frac{1 - q^{\langle \Lambda + \rho, \gamma \rangle}}{1 - q^{\langle \rho, \gamma \rangle}} \right)^{\operatorname{mult}\gamma} . $$ {#eq:wkch-principal}
:::

::: proof
*Tính hữu hạn.* Viết $\gamma = \sum_i k_i \alpha_i^\vee$. Khi đó $\langle \rho, \gamma \rangle = \sum_i k_i$ là chiều cao của $\gamma$, và $\langle \Lambda + \rho, \gamma \rangle = \sum_i k_i (m_i + 1) \ge \langle \rho, \gamma \rangle$, với $m_i = \langle \Lambda, \alpha_i^\vee \rangle \ge 0$. Mỗi chiều cao chỉ có hữu hạn $\gamma$, nên tích được xác định trong $\mathbb{Z}[\![q]\!]$.

*Một tổng trên $W$.* Với $\lambda = \Lambda + \rho$, áp dụng $F$ cho $e^{-\lambda}\sum_w \varepsilon(w) e^{w\lambda}$. Số hạng ứng với $w$ trở thành
$$ q^{\langle \lambda - w\lambda, \rho^\vee \rangle} = q^{\langle \lambda, \rho^\vee - (w^\vee)^{-1}\rho^\vee \rangle} . $$
Bây giờ dùng @thm:wkch-denominator cho $A^T$, theo các biến $e^{-\alpha_i^\vee}$. Ánh xạ $e^{-\alpha_i^\vee} \mapsto q^{\langle \lambda, \alpha_i^\vee \rangle}$ là một đồng cấu vành vào $\mathbb{Z}[\![q]\!]$, vì mọi $\langle \lambda, \alpha_i^\vee \rangle = m_i + 1$ đều dương. Như trong bước đầu, mỗi lũy thừa của $q$ chỉ đến từ hữu hạn $\gamma$. Đồng cấu này gửi $e^{-\gamma}$ đến $q^{\langle \lambda, \gamma \rangle}$. Vậy
$$ \sum_{w \in W} \varepsilon(w)\, q^{\langle \lambda, \rho^\vee - (w^\vee)^{-1}\rho^\vee \rangle} = \prod_{\gamma \in \Delta^\vee_+} \big(1 - q^{\langle \lambda, \gamma \rangle}\big)^{\operatorname{mult}\gamma} . $$

*Kết thúc.* Nhân @eq:wkch-character-formula với $e^{-\lambda}$. Ta được $\big(e^{-\Lambda}\operatorname{ch} L(\Lambda)\big) \cdot R = e^{-\lambda} \sum_w \varepsilon(w) e^{w\lambda}$. Áp dụng $F$. Vế phải cho tích ở trên. Nhân tử $R$ là trường hợp $\Lambda = 0$, theo @thm:wkch-denominator; nó cho cùng tích đó với $\rho$ thay cho $\lambda$. Số hạng hằng của nó là $1$, nên nó khả nghịch trong $\mathbb{Z}[\![q]\!]$. Chia cho nó.
:::

Giả thiết $\Lambda \in P_+$ được dùng hai lần. Công thức cần $L(\Lambda)$ khả tích, và phép thế cần mọi $\langle \Lambda + \rho, \alpha_i^\vee \rangle > 0$.

Ma trận chuyển vị chỉ xuất hiện ở một chỗ. Sau khi áp dụng $F$, tổng trên $W$ là một tổng các lũy thừa $q^{\langle \lambda, \gamma \rangle}$ với $\gamma \in \mathfrak{h}$. Vậy nó là một đồng nhất thức mẫu thức theo các biến $e^{-\alpha_i^\vee}$, tức là đồng nhất thức cho $A^T$, với các nghiệm và các bội của $A^T$. Với $\mathfrak{sl}_3$ và $\widehat{\mathfrak{sl}}_2$, ma trận là đối xứng, và $\Delta^\vee_+$ là $\Delta_+$ với $\alpha_i^\vee$ thay cho $\alpha_i$. Với $G_2$ có $a_{12} = -1$ và $a_{21} = -3$, điều này sai: $r_2\alpha_1 = \alpha_1 + 3\alpha_2$ là một nghiệm của $A$, nhưng $\alpha_1^\vee + 3\alpha_2^\vee$ không là nghiệm của $A^T$; ở đó $3\alpha_1^\vee + \alpha_2^\vee$ mới là một nghiệm. Phép kiểm thử `TestPrincipal` của `examples/A20/character` so sánh hai vế của @eq:wkch-principal đến $q^{14}$ với $\widehat{\mathfrak{sl}}_2$, đến $q^{12}$ với $G_2$ và với ma trận afin xoắn $A_2^{(2)}$, đến $q^{10}$ với $a_{12} = a_{21} = -3$, và đến $q^9$ với $A_2^{(1)}$.

## Môđun cơ bản của $\widehat{\mathfrak{sl}}_2$

Lấy $\widehat{\mathfrak{sl}}_2$ và $\Lambda = \Lambda_0$, nên $\langle \Lambda_0 + \rho, \alpha_0^\vee \rangle = 2$ và $\langle \Lambda_0 + \rho, \alpha_1^\vee \rangle = 1$. Với $\delta = \alpha_0 + \alpha_1$, các nghiệm dương là $n\delta + \alpha_1$ với $n \ge 0$, $n\delta - \alpha_1$ với $n \ge 1$, và $n\delta$ với $n \ge 1$, tất cả đều có bội $1$ (Chương 5). Bảng cho chiều cao của chúng và các số mũ $\langle \Lambda_0 + \rho, \gamma \rangle$.

| Nghiệm $\gamma$ | $\langle \rho, \gamma \rangle$ | $\langle \Lambda_0 + \rho, \gamma \rangle$ |
|---|---|---|
| $n\delta + \alpha_1$, $n \ge 0$ | $2n + 1$ | $3n + 1$ |
| $n\delta - \alpha_1$, $n \ge 1$ | $2n - 1$ | $3n - 1$ |
| $n\delta$, $n \ge 1$ | $2n$ | $3n$ |

Cột thứ ba nhận mỗi giá trị $k \ge 1$ đúng một lần. Vậy tử số của @eq:wkch-principal là $\prod_{k \ge 1}(1 - q^k)$. Cột thứ hai nhận mỗi giá trị lẻ hai lần và mỗi giá trị chẵn một lần. Vậy mẫu số là $\prod_{k \ge 1}(1 - q^k) \prod_{n \ge 1}(1 - q^{2n - 1})$, và
$$ F_{\Lambda_0}(q) = \prod_{n \ge 1} \frac{1}{1 - q^{2n - 1}} = 1 + q + q^2 + 2q^3 + 2q^4 + 3q^5 + 4q^6 + \cdots . $$ {#eq:wkch-odd-parts}
Hệ số của $q^k$ là số các phân hoạch của $k$ thành các phần lẻ. Các tổng trong @fig:wkch-principal khớp với số này, và chương trình kiểm tra điều đó đến $q^{14}$, tại đó hệ số là $22$. Do tính đối xứng của sơ đồ, ta cũng có $F_{\Lambda_1} = F_{\Lambda_0}$. @exr:wkch-principal-level-three xét $2\Lambda_0 + \Lambda_1$.

::: check chk:wkch-principal

1. Cho $A = (2)$ và $\langle \Lambda, \alpha_1^\vee \rangle = m$. Tìm $F_\Lambda$ từ @eq:wkch-principal, và kiểm tra rằng $F_\Lambda(1) = \dim L(\Lambda)$.
2. Tìm hệ số của $q^5$ trong @eq:wkch-odd-parts, và so sánh nó với tổng in màu của đường chéo $a + b = 5$ trong @fig:wkch-principal.
:::
