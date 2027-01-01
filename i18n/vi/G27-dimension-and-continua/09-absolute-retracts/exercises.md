---
title: "Bài tập"
source: content/G27-dimension-and-continua/09-absolute-retracts/exercises.md
source_hash: "8ed2a5d5"
translator: agent
reviewed_by: ""
---

::: exercise exr:anrs-cells {level=1}
Chỉ ra rằng mỗi không gian đồng phôi với $[0, 1]^n$ hoặc với $\mathbb{R}^n$ là một AR, với $n \ge 1$.
:::

::: exercise exr:anrs-spheres {level=1}
Chỉ ra rằng mặt cầu $S^n$ là một ANR và không phải là một AR, với $n \ge 1$.
:::

::: exercise exr:anrs-finite-sets {level=1}
Chỉ ra rằng mỗi không gian mêtric hữu hạn là một ANR, và nó là một AR khi và chỉ khi nó có đúng một điểm.
:::

::: exercise exr:anrs-close-sphere {level=2}
Cho $f, g \colon T \to S^n$ là các ánh xạ sao cho $|f(t) - g(t)| < 2$ với mọi $t$. Chỉ ra rằng $f \simeq g$.
:::

::: exercise exr:anrs-contractible {level=2}
Chỉ ra rằng mỗi AR là co rút được.
:::

::: exercise exr:anrs-contractible-anr {level=2}
Chỉ ra rằng mỗi ANR co rút được là một AR.
:::

::: exercise exr:anrs-cantor-cone {level=2}
Cho $K$ là tập Cantor. Chỉ ra rằng nón $CK$ co rút được và không phải là một ANR.
:::

::: exercise exr:anrs-nonconvex {level=2}
Chỉ ra rằng ánh xạ đồng nhất của $S^1$ không mở rộng được thành một ánh xạ $D^2 \to S^1$, và mỗi phép mở rộng $D^2 \to \mathbb{R}^2$ đều nhận giá trị $0$. Vậy các giá trị trong @thm:anrs-dugundji không thể luôn nằm trong $f(A)$.
:::

::: exercise exr:anrs-sine {level=2}
Chỉ ra rằng đường cong sin đóng $S$ của @prop:mcon-sine-curve không phải là một ANR.
:::

::: exercise exr:anrs-graphs {level=2}
Chỉ ra rằng mỗi đồ thị tôpô hữu hạn (@def:svk-graph) là một ANR, và một đồ thị tôpô hữu hạn liên thông là một AR khi và chỉ khi nó là một cây.
:::

::: exercise exr:anrs-path-components {level=2}
Chỉ ra rằng mỗi ANR liên thông đường địa phương, và một ANR compact có hữu hạn thành phần liên thông đường, mỗi thành phần là một ANR.
:::

::: exercise exr:anrs-earring-words {level=2 compute=true}
Chạy các phép kiểm tra của examples/G27/earring và in ra ảnh của vòng hoán tử $c$ trong $F_n$ với $n \le 8$. Sau đó chứng minh rằng ảnh này có độ dài rút gọn $2n$ với mỗi $n \ge 2$.
:::

::: exercise exr:anrs-circle-power {level=3}
Chỉ ra rằng không gian khả mêtric compact $(S^1)^{\mathbb{N}}$ không phải là một ANR.
:::

::: exercise exr:anrs-homology {level=3}
Chỉ ra rằng mỗi nhóm đồng điều kỳ dị của một ANR compact là hữu hạn sinh.
:::

::: exercise exr:anrs-locally-convex {level=4 source=dugundji1951}
Chứng minh @thm:anrs-dugundji cho một không gian lồi địa phương $E$ thay cho một không gian định chuẩn. (Một không gian lồi địa phương là một không gian vectơ thực với một tôpô sao cho phép cộng và phép nhân với vô hướng liên tục, và trong đó mỗi lân cận của một điểm chứa một lân cận lồi của điểm ấy.)
:::

::: exercise exr:anrs-lean {level=2 lean=true}
Phát biểu trong Lean rằng đĩa đơn vị đóng của $\mathbb{R}^2$ có một phép co rút lên mỗi điểm của nó, và chứng minh điều này.

```lean
import Mathlib

example (p : Metric.closedBall (0 : EuclideanSpace ℝ (Fin 2)) 1) :
    ∃ r : C(Metric.closedBall (0 : EuclideanSpace ℝ (Fin 2)) 1,
      Metric.closedBall (0 : EuclideanSpace ℝ (Fin 2)) 1),
      (∀ x, r x = p) ∧ r p = p := by
  sorry
```
:::

## Cùng trao đổi

- Hãy giải thích cho một người bạn vì sao đường tròn chỉ mở rộng được các ánh xạ lên một lân cận. Hãy dùng ánh xạ $x \mapsto x / |x|$ trên đĩa thủng.
- Chứng minh của Dugundji dùng các quả cầu bán kính $d(x, A) / 2$. Điều gì hỏng nếu ta dùng các quả cầu có bán kính cố định?
- Bông tai Hawaii và tổng nêm của đếm được đường tròn với tôpô CW có cùng các điểm. Vì sao không gian thứ hai không khả mêtric, và vì sao các nhóm cơ bản của chúng khác nhau?
- *Dạy lại cho người khác.* Vẽ nón trên một đường tròn lên bảng, và chỉ ra phép mở rộng của một ánh xạ vào nón ấy theo chứng minh của @thm:anrs-polyhedra.
- Dự án: Mở rộng examples/G27/earring cho các vòng chạy quanh $C_k$ đúng $k$ lần, và nghiên cứu ảnh của chúng trong các nhóm tự do $F_n$.
