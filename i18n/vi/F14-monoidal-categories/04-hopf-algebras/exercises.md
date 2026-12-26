---
title: Bài tập
source: content/F14-monoidal-categories/04-hopf-algebras/exercises.md
source_hash: "3395f768"
translator: agent
reviewed_by: ""
---

::: exercise exr:hpfm-counit {level=1}
Cho $\varepsilon$ và $\varepsilon'$ là các đối đơn vị cho cùng một phép đối nhân $\Delta$ trên $C$. Chứng minh rằng $\varepsilon = \varepsilon'$.
:::

::: exercise exr:hpfm-ordinal-count {level=1}
1. Chứng minh rằng $\mathsf{Ord}$ có 15 cấu xạ $4 \to 3$.
2. Tìm số các cấu xạ $m \to n$ với $n \ge 1$.
:::

::: exercise exr:hpfm-two-variables {level=1}
Tính $\Delta(x^2 y)$ trong $K[x, y]$, trong đó $x$ và $y$ là nguyên thủy.
:::

::: exercise exr:hpfm-cocommutative {level=1}
Cho $G$ là một nhóm hữu hạn. Chứng minh rằng $K[G]$ đối giao hoán, và $K^G$ đối giao hoán khi và chỉ khi $G$ là nhóm abel.
:::

::: exercise exr:hpfm-matrix-dual {level=2}
Cho $C$ là đối đại số các ma trận $n \times n$ trong @ex:hpfm-coalgebras. Chứng minh rằng $C^*$ với tích chập đẳng cấu với đại số $M_n(K)$.
:::

::: exercise exr:hpfm-maps {level=2}
1. Chứng minh rằng một cấu xạ đối đại số $f \colon C \to D$ đưa $G(C)$ vào $G(D)$.
2. Cho $G$ và $H$ là các nhóm. Chứng minh rằng các ánh xạ song đại số $K[G] \to K[H]$ tương ứng với các đồng cấu $G \to H$.
:::

::: exercise exr:hpfm-functions {level=2}
Cho $M$ là một vị nhóm hữu hạn.

1. Chứng minh rằng $K^M$ với $\Delta(f)(m, n) = f(mn)$ và $\varepsilon(f) = f(1)$ là một song đại số.
2. Tìm các phần tử kiểu nhóm của nó. Suy ra rằng $M$ có nhiều nhất $|M|$ đồng cấu đến vị nhóm nhân của $K$.
:::

::: exercise exr:hpfm-matrices {level=2}
Cho $n \ge 2$. Chứng minh rằng $M_n(K)$ không có cấu trúc song đại số nào.
:::

::: exercise exr:hpfm-matrix-functions {level=2}
Cho $A = K[x_{ij}]$ là đại số đa thức với $n^2$ biến.

1. Chứng minh rằng $\Delta(x_{ij}) = \sum_k x_{ik} \otimes x_{kj}$ và $\varepsilon(x_{ij}) = \delta_{ij}$ làm cho $A$ thành một song đại số.
2. Chứng minh rằng $\det(x_{ij})$ có kiểu nhóm. Suy ra rằng $A$ không phải là một đại số Hopf.
:::

::: exercise exr:hpfm-sl2 {level=2}
Cho $A = K[a, b, c, d] / (ad - bc - 1)$, với phép đối nhân của @exr:hpfm-matrix-functions cho ma trận có các hàng $(a, b)$ và $(c, d)$. Chứng minh rằng $A$ là một song đại số, tìm $S$ trên các phần tử sinh, và kiểm tra @eq:hpfm-antipode.
:::

::: exercise exr:hpfm-dimension-two {level=2}
Cho $H$ là một đại số Hopf có số chiều 2 trên $\mathbb{C}$. Chứng minh rằng $H \cong \mathbb{C}[\mathbb{Z}/2]$. (Hạt nhân của $\varepsilon$ là một iđêan có số chiều 1. Lấy $x$ trong đó, và viết $\Delta(x)$ với một số chưa biết.)
:::

::: exercise exr:hpfm-lean {level=2 lean=true}
Trong chứng minh của @thm:hpfm-antipode, các ánh xạ $L$ và $R$ là nghịch đảo của $\mu$ đối với tích chập. Hãy coi điều này là đã cho và chứng minh $S(xy) = S(y) S(x)$ trong Lean. Trong Mathlib, `toConv f` là ánh xạ tuyến tính $f$ xem như một phần tử của đại số tích chập.

```lean
import Mathlib.RingTheory.HopfAlgebra.Convolution

open HopfAlgebra LinearMap TensorProduct WithConv

example {K H : Type*} [Field K] [Ring H] [HopfAlgebra K H]
    (hL : toConv (antipode K ∘ₗ mul' K H) * toConv (mul' K H) = 1)
    (hR : toConv (mul' K H) * toConv (mul' K H ∘ₗ
      map (antipode K) (antipode K) ∘ₗ (TensorProduct.comm K H H).toLinearMap) = 1)
    (x y : H) : antipode K (x * y) = antipode K y * antipode K x := by
  sorry
```
:::

::: exercise exr:hpfm-grouplike-taft {level=3}
Chứng minh rằng các phần tử kiểu nhóm của $H_{n, q}$ là $1, g, \dots, g^{n - 1}$.
:::

::: exercise exr:hpfm-frobenius-unique {level=3}
Cho $A$ là một đại số Frobenius với dạng $\tau$. Chứng minh rằng chỉ có một phép đối nhân như trong phần 3 của @thm:hpfm-frobenius.
:::

::: exercise exr:hpfm-sub-bialgebra {level=3}
Cho $H$ là một đại số Hopf, và cho $B \subseteq H$ là một đại số con hữu hạn chiều với $\Delta(B) \subseteq B \otimes B$. Chứng minh rằng $S(B) \subseteq B$, nên $B$ là một đại số Hopf. Với $H = K[G]$, đây là khẳng định nào về nhóm?
:::

::: exercise exr:hpfm-commutative-pictures {level=4 source=kassel1995}
Cho $H$ là một vị nhóm Hopf trong một phạm trù monoidal đối xứng với $\mu \circ \sigma = \mu$. Chứng minh $S \circ S = 1_H$ bằng một dãy hình vẽ, không dùng phần tử. Phát biểu kết quả đối ngẫu, và giải thích vì sao nó không cần một chứng minh mới.
:::

## Cùng trao đổi

- Hãy dạy lại: giải thích cho một người bạn vì sao một tập hợp chỉ có một cách sao chép, còn một không gian vectơ có nhiều phép đối nhân. Hãy dùng hai mặt của một đồng xu, trước hết là một tập hợp, rồi là các vectơ cơ sở.
- Một nhóm có thể được cho bởi một phép nhân và một đơn vị, và khi đó việc có nghịch đảo là một tính chất. Những phần nào của một đại số Hopf là dữ liệu, và những phần nào là tính chất?
- Dự án: mở rộng gói Go để nó tìm ánh xạ đối cực của một song đại số từ ánh xạ trượt. Thử nó trên các đại số vị nhóm của mọi vị nhóm có 3 phần tử.
