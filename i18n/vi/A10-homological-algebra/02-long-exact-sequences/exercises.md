---
title: "Bài tập"
source: content/A10-homological-algebra/02-long-exact-sequences/exercises.md
source_hash: "bf6e3aff"
translator: agent
reviewed_by: ""
---

::: exercise exr:lexh-mod-three {level=1}
Một phức $C$ các nhóm abel tự do có $H^0(C) = \mathbb{Z} \oplus \mathbb{Z}/9$ và không có đối đồng điều nào khác. Tìm $H^i(C/3C)$ với mọi $i$.
:::

::: exercise exr:lexh-zero-map {level=1}
Chỉ ra rằng nón của cấu xạ không $0\colon A \to B$ là $A[1] \oplus B$. @eq:lexh-cone-long trở thành gì?
:::

::: exercise exr:lexh-cone-iso {level=1}
Cho $f\colon A \to B$ là một đẳng cấu của các phức. Viết một đồng luân cho thấy rằng $\operatorname{cone}(f)$ co rút được, và kiểm tra nó. (Gợi ý: thay đổi $h$ trong @eq:lexh-cone-identity.)
:::

::: exercise exr:lexh-acyclic-term {level=1}
Cho $0 \to A \to B \to C \to 0$ là một dãy khớp ngắn các phức trong một phạm trù abel, và cho $A$ là acyclic. Các số hạng nào của dãy khớp dài triệt tiêu, và điều gì suy ra cho $B \to C$? Bạn được gì nếu $H^i(A) = 0$ chỉ với $i \neq 0$?
:::

::: exercise exr:lexh-natural {level=2}
Chứng minh @prop:lexh-natural bằng @prop:lexh-delta-formula.
:::

::: exercise exr:lexh-homotopic-cones {level=2}
Cho $f\colon A \to B$, $f'\colon A' \to B'$, $\alpha\colon A \to A'$ và $\beta\colon B \to B'$ là các cấu xạ phức, và cho $\beta f - f'\alpha = dt + td$ với một đồng luân $t$.

1. Chỉ ra rằng $u(a, b) = (\alpha a,\ \beta b + ta)$ là một cấu xạ $\operatorname{cone}(f) \to \operatorname{cone}(f')$ với $u\iota = \iota'\beta$ và $\pi' u = \alpha[1]\pi$.
2. Suy ra rằng các cấu xạ đồng luân với nhau $f, f'\colon A \to B$ có các nón đẳng cấu.
:::

::: exercise exr:lexh-composite {level=2}
Cho $f\colon A \to B$ là một cấu xạ phức, và cho $e\colon A' \to A$ và $g\colon B \to B'$ là các tương đương đồng luân. Chỉ ra rằng $\operatorname{cone}(fe)$, $\operatorname{cone}(f)$ và $\operatorname{cone}(gf)$ tương đương đồng luân với nhau. (Gợi ý: dùng @exr:lexh-homotopic-cones, @eq:lexh-hom-out và bổ đề năm.)
:::

::: exercise exr:lexh-euler {level=2}
Cho $0 \to A \to B \to C \to 0$ là một dãy khớp ngắn các phức các không gian vectơ, và cho $\chi(A) = \sum_i (-1)^i \dim H^i(A)$ khi đối đồng điều của $A$ có số chiều toàn phần hữu hạn.

1. Chỉ ra rằng nếu hai trong ba phức có đối đồng điều với số chiều toàn phần hữu hạn, thì phức thứ ba cũng vậy, và khi đó $\chi(B) = \chi(A) + \chi(C)$. Các số hạng của các phức có thể có số chiều vô hạn.
2. Chỉ ra rằng $\chi(\operatorname{cone}(f)) = \chi(B) - \chi(A)$ với mọi cấu xạ $f\colon A \to B$ giữa các phức như vậy.
:::

::: exercise exr:lexh-filtered {level=2}
Chứng minh @prop:lexh-filtered. (Gợi ý: phần 1 là một phép săn với các phần tử. Với phần 2, dùng @prop:chcx-exact-functors.)
:::

::: exercise exr:lexh-two-of-three {level=2}
Cho $(\alpha, \beta, \gamma)$ là một cấu xạ của các dãy khớp ngắn các phức trong một phạm trù abel. Chỉ ra rằng nếu hai trong số $\alpha$, $\beta$ và $\gamma$ là tựa đẳng cấu, thì cấu xạ thứ ba cũng vậy. Cho một ví dụ trong đó $\alpha$ và $\gamma$ là $0$ trên đối đồng điều và $\beta$ thì khác $0$.
:::

::: exercise exr:lexh-not-split {level=3}
Cho $A \to B \to C$ là một dãy chẻ ra theo từng bậc trong một phạm trù cộng tính, với $s$, $r$ và $\theta$ như trong @thm:lexh-split-cone.

1. Chỉ ra rằng mọi cách chọn khác của các phép chẻ là $s' = s + fu$ và $r' = r - ug$ với một họ $u^i\colon C^i \to A^i$, và rằng $\theta' = \theta + du - ud$.
2. Suy ra rằng có thể chọn $s$ giao hoán với $d$ đúng khi $\theta\colon C \to A[1]$ đồng luân với $0$.
3. Chỉ ra rằng $0 \to \mathbb{Z} \to \operatorname{cone}(1_{\mathbb{Z}}) \to \mathbb{Z}[1] \to 0$ chẻ ra ở từng bậc và không chẻ ra như một dãy các phức.
:::

::: exercise exr:lexh-hexagon {level=3}
Một *phức tuần hoàn* gồm hai nhóm abel $C^0, C^1$ và các đồng cấu $d\colon C^0 \to C^1$ và $d\colon C^1 \to C^0$ với cả hai $d^2 = 0$. Vậy các bậc là các số nguyên modulo $2$. Nó có hai nhóm đối đồng điều $H^0$ và $H^1$.

1. Chỉ ra rằng một dãy khớp ngắn các phức tuần hoàn cho một lục giác khớp gồm sáu nhóm.
2. Giả sử $H^0(C)$ và $H^1(C)$ hữu hạn, và đặt $h(C) = |H^0(C)| / |H^1(C)|$. Chỉ ra rằng $h(B) = h(A) h(C)$ trong một dãy khớp ngắn mà trong đó mọi nhóm này hữu hạn.
3. Cho $C^0$ và $C^1$ hữu hạn. Chỉ ra rằng $h(C) = |C^0| / |C^1|$. Vậy $h(C) = 1$ khi chúng có cùng cấp.
:::

::: exercise exr:lexh-triple {level=3}
Chứng minh @prop:lexh-triple. Liệt kê các mảnh giao hoán của bện, và với mỗi mảnh, nêu cấu xạ của các dãy khớp ngắn chứng minh nó.
:::

::: exercise exr:lexh-negative {level=3}
Cho $\mathcal{A}$ là abel. Gọi một dãy $A \to B \to Z \to A[1]$ trong $\mathsf{K}(\mathcal{A})$ là *phân biệt* khi nó đẳng cấu với một tam giác nón $(f, \iota, \pi)$, và là *âm* khi nó đẳng cấu với một trong các dãy $(f, \iota, -\pi)$. Một đẳng cấu gồm các đẳng cấu $\alpha$, $\beta$, $\gamma$ và $\alpha[1]$.

1. Chỉ ra rằng nếu $(u, v, w)$ là âm thì $(v, w, -u[1])$ cũng vậy. Vậy @thm:lexh-rotation có cùng dạng cho các dãy âm.
2. Chỉ ra rằng với một dãy khớp ngắn các phức, dãy âm của $f$ cho cấu xạ nối $\delta$ mà không có dấu.
3. Cho $f = 3\colon \mathbb{Z} \to \mathbb{Z}$. Chỉ ra rằng $\operatorname{Hom}_{\mathsf{K}(\mathsf{Ab})}(\operatorname{cone}(f), \operatorname{cone}(f)) = \mathbb{Z}/3$, và rằng $(f, \iota, \pi)$ không âm.
:::

::: exercise exr:lexh-couple {level=4 source=weibel1994}
Dự án. Cho $C$ là một phức bị chặn các nhóm abel tự do hạng hữu hạn và $p$ là một số nguyên tố. Cho $D$ là tổng của các $H^i(C)$ và $E$ là tổng của các $H^i(C/pC)$. Dãy khớp dài của @eq:lexh-n với $n = p$ là một tam giác khớp $D \xrightarrow{p} D \xrightarrow{\rho} E \xrightarrow{\delta} D$.

1. Đặt $D' = pD$ và $E' = \ker \beta / \operatorname{im} \beta$. Tìm các cấu xạ làm cho $D' \to D' \to E' \to D'$ khớp, với $p$ là cấu xạ thứ nhất. (Gợi ý: gửi $px$ đến lớp của $\rho(x)$.)
2. Lặp lại điều này. Chỉ ra rằng một hạng tử $\mathbb{Z}/p^k$ của $H^{i+1}(C)$ cho hai lớp sống sót đến bước $k$, và rằng hợp thành nối của bước đó nối chúng với nhau.
3. Các nhóm $E$ của mọi bước xác định phần nào của $H(C)$? So sánh với dãy phổ Bockstein trong [@weibel1994, Section 5.9].
:::

::: exercise exr:lexh-realize {level=4 source=weibel1994}
Dự án. Các dãy khớp dài các $R$-môđun nào đến từ một dãy khớp ngắn các phức các $R$-môđun?

1. Cho $R$ là một trường. Chỉ ra rằng mọi dãy khớp dài đều đến từ một dãy như vậy.
2. Cho $R = \mathbb{Z}/4$, và xét dãy khớp $0 \to \mathbb{Z}/2 \to \mathbb{Z}/4 \xrightarrow{2} \mathbb{Z}/4 \xrightarrow{2} \mathbb{Z}/4 \to \mathbb{Z}/2 \to 0$. Đọc nó như $H^0(B) \to H^0(C) \to H^1(A) \to H^1(B) \to H^1(C)$, với $H^0(B) = \mathbb{Z}/2$, và mọi nhóm khác là $0$. Chỉ ra rằng nó không đến từ các phức trên $\mathbb{Z}/4$.
3. Chỉ ra rằng cùng dãy đó đến từ các phức các nhóm abel. Tính chất nào của vành quyết định điều này? (Gợi ý: đọc Chương 5 về $\operatorname{Ext}^3$.)
:::

::: exercise exr:lexh-compute-bockstein {level=2 compute=true}
Viết một chương trình nhận một phức bị chặn $C$ các nhóm abel tự do hạng hữu hạn và một số nguyên tố $p$, và trả về các ma trận của mọi $\beta\colon H^i(C/pC) \to H^{i+1}(C/pC)$. Kiểm thử $\beta^2 = 0$ trên các phức ngẫu nhiên. So sánh hạng của $\beta$ với số các hạng tử $\mathbb{Z}/p$ trong đối đồng điều của $C$, mà bạn tìm bằng @alg:chcx-cohomology.
:::

::: exercise exr:lexh-lean-cone {level=2 lean=true}
Mathlib có nón dưới dạng `CochainComplex.mappingCone`, và tam giác nón của nó là phân biệt trong phạm trù đồng luân. Chứng minh rằng một cấu xạ có nón acyclic là một tựa đẳng cấu.

```lean
import Mathlib

open CategoryTheory

example {V : Type*} [Category V] [Abelian V] {A B : CochainComplex V ℤ}
    (f : A ⟶ B) (h : (CochainComplex.mappingCone f).Acyclic) : QuasiIso f := by
  sorry
```
:::

::: lean exr:lexh-lean-cone
:::
