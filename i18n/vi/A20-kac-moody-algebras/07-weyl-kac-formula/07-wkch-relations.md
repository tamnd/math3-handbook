---
title: "Các hệ thức cho các môđun khả tích"
source: content/A20-kac-moody-algebras/07-weyl-kac-formula/07-wkch-relations.md
source_hash: "6bb2f77b"
translator: agent
reviewed_by: ""
---

Vectơ trọng cao nhất của $L(\Lambda)$ thỏa các hệ thức $f_i^{m_i + 1} v = 0$. Với $A$ đối xứng hóa được, các hệ thức này cùng với các điều kiện trọng cao nhất xác định $L(\Lambda)$.

## Các hệ thức

::: proposition prop:wkch-relations (Các hệ thức cho $L(\Lambda)$) {lean="none: planned for Math3/A20/Ch07Character.lean, which is not written yet"}
Cho $A$ đối xứng hóa được, cho $\Lambda \in P_+$, và đặt $m_i = \langle \Lambda, \alpha_i^\vee \rangle$. Cho $J$ là môđun con của $M(\Lambda)$ sinh bởi các vectơ $u_i = f_i^{m_i + 1} v_\Lambda$ với $i = 1, \dots, n$. Khi đó
$$ L(\Lambda) \cong M(\Lambda)/J . $$ {#eq:wkch-relations}
Vậy $L(\Lambda)$ được sinh bởi một vectơ $v$ với các hệ thức $e_i v = 0$, $hv = \langle \Lambda, h \rangle v$ và $f_i^{m_i + 1} v = 0$.
:::

::: proof
*Các vectơ $u_i$.* Phép tính trong chứng minh của @thm:ihwm-integrable, ở bước dẫn đến $f_i^{m_i + 1} v = 0$, chỉ dùng $e_j v = 0$ và trọng của $v$. Trong $M(\Lambda)$, phép tính đó chỉ ra rằng $e_j u_i = 0$ với mọi $j$. Vậy $U(\mathfrak{n}_+)$ đưa $u_i$ vào $\mathbb{C}u_i$. Nhờ phân tích $U(\mathfrak{g}) = U(\mathfrak{n}_-)U(\mathfrak{h})U(\mathfrak{n}_+)$ của @thm:pbw-theorem, ta được $J = \sum_i U(\mathfrak{n}_-)u_i$. Các trọng của nó đều $< \Lambda$.

*Thương là khả tích.* Đặt $V = M(\Lambda)/J$, và cho $v$ là ảnh của $v_\Lambda$. Khi đó $V \neq 0$, và $V$ là một môđun trọng cao nhất với trọng cao nhất $\Lambda$, nên $V = \bigoplus_\lambda V_\lambda$. Ngoài ra $f_i^{m_i + 1} v = 0$ với mọi $i$. Bước “từ 2 suy ra 1” trong chứng minh của @thm:ihwm-integrable chỉ dùng các sự kiện này và @prop:kmal-locally-nilpotent. Vậy $V$ khả tích.

*Kết thúc.* Theo @cor:wkch-irreducible, $V \cong L(\Lambda)$.
:::

Nếu không có công thức đặc trưng, ta chỉ biết rằng $L(\Lambda)$ là một thương của $M(\Lambda)/J$. Công thức buộc hai đặc trưng phải bằng nhau, và khi đó ánh xạ là một đẳng cấu.

Với $\widehat{\mathfrak{sl}}_2$ và $\Lambda_0$, các số $m_0, m_1$ là $1, 0$. Vậy $L(\Lambda_0)$ là thương của $M(\Lambda_0)$ theo môđun con sinh bởi $f_0^2 v_{\Lambda_0}$ và $f_1 v_{\Lambda_0}$. Ở trọng $\Lambda_0 - \alpha_0 - \alpha_1$, không gian trọng của $M(\Lambda_0)$ có cơ sở $f_0 f_1 v_{\Lambda_0}$, $f_1 f_0 v_{\Lambda_0}$, và $J$ chứa $f_0 f_1 v_{\Lambda_0}$. Công thức của @sec:wkch-denominator cho $\dim L(\Lambda_0)_{\Lambda_0 - \alpha_0 - \alpha_1} = K(1, 1) - K(1, 0) = 2 - 1 = 1$. Vậy ở trọng đó, $J$ chính là đường thẳng đi qua $f_0 f_1 v_{\Lambda_0}$.

## Khởi đầu của một giải thức

Vectơ $u_i$ có trọng $\Lambda - (m_i + 1)\alpha_i = r_i(\Lambda + \rho) - \rho$. Theo phần 2 của @prop:ihwm-verma, môđun $U(\mathfrak{g})u_i$ là một thương của $M(r_i(\Lambda + \rho) - \rho)$, qua một ánh xạ gửi vectơ trọng cao nhất đến $u_i$. Các ánh xạ này cho dãy
$$ \bigoplus_{i=1}^{n} M\big(r_i(\Lambda + \rho) - \rho\big) \longrightarrow M(\Lambda) \longrightarrow L(\Lambda) \longrightarrow 0 . $$ {#eq:wkch-resolution}
Ảnh của ánh xạ thứ nhất là $J$, nên dãy này khớp theo @prop:wkch-relations.

Theo @cor:wkch-irreducible và @eq:ihwm-verma-character,
$$ \operatorname{ch} L(\Lambda) = \sum_{w \in W} \varepsilon(w)\, \operatorname{ch} M\big(w(\Lambda + \rho) - \rho\big) . $$
Dãy @eq:wkch-resolution cho các số hạng có $\ell(w) \le 1$. Dãy này kéo dài sang trái: ở vị trí $k$ là tổng của các $M(w(\Lambda + \rho) - \rho)$ trên mọi $w$ có $\ell(w) = k$. Đó là giải thức Bernstein-Gelfand-Gelfand. Ta không chứng minh rằng nó khớp; một chứng minh có trong [@heckenbergerkolb2007].

Mỗi $M(\mu)$ là môđun tự do trên $U(\mathfrak{n}_-)$, nên giải thức này tính đồng điều của $\mathfrak{n}_-$ với hệ số trong $L(\Lambda)$. Sau khi lấy tích tensor với môđun phải tầm thường $\mathbb{C}$ trên $U(\mathfrak{n}_-)$, với mỗi $w$ còn lại một đường thẳng. Các đường thẳng này có các trọng khác nhau, nên mọi ánh xạ giữa chúng đều bằng $0$. Kết quả là
$$ H_k\big(\mathfrak{n}_-, L(\Lambda)\big) \cong \bigoplus_{\ell(w) = k} \mathbb{C}_{w(\Lambda + \rho) - \rho} \quad \text{như các } \mathfrak{h}\text{-môđun} . $$
Kostant chứng minh điều này trong kiểu hữu hạn, còn Garland và Lepowsky chứng minh nó với $A$ đối xứng hóa được [@garlandlepowsky1976]. Tổng đan dấu của các đặc trưng của các xích $\Lambda^k \mathfrak{n}_- \otimes L(\Lambda)$ là $\operatorname{ch} L(\Lambda) \prod_{\alpha > 0}(1 - e^{-\alpha})^{\operatorname{mult}\alpha}$. Vậy định lý của họ cho một chứng minh thứ hai của công thức đặc trưng. Ta chỉ phát biểu định lý đó, không chứng minh; @exr:wkch-garland-lepowsky phác thảo các bước chính.

::: check chk:wkch-relations

1. Với $\widehat{\mathfrak{sl}}_2$ và $\Lambda = \Lambda_1$, hãy viết các phần tử sinh của $J$.
2. Vì sao mọi trọng của $J$ đều $< \Lambda$?
:::
