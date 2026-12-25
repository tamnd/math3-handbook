---
title: "Bài tập"
source: content/A10-homological-algebra/01-chain-complexes/exercises.md
source_hash: "79f052b0"
translator: agent
reviewed_by: ""
---

::: exercise exr:chcx-small {level=1}
Cho $C$ là $\mathbb{Z} \to \mathbb{Z}^2 \to \mathbb{Z}$ ở các bậc $0, 1, 2$, với $d(n) = (2n, 0)$ và $d(u, v) = 3v$. Kiểm tra rằng $d^2 = 0$, và tìm đối đồng điều.
:::

::: exercise exr:chcx-euler {level=1}
Một phức các không gian vectơ có các số hạng với số chiều $2, 5, 4, 1$ ở các bậc $0, 1, 2, 3$, và $0$ ở các bậc khác. Đối đồng điều của nó có $\dim H^0 = 1$ và $H^2 = H^3 = 0$. Tìm $\dim H^1$ và hạng của ba vi phân.
:::

::: exercise exr:chcx-shift-write {level=1}
Cho $C$ là $C^0 \xrightarrow{d^0} C^1 \xrightarrow{d^1} C^2$, với $0$ ở các bậc khác. Viết $C[1]$, $C[-1]$ và $C[2]$ cùng bậc của các số hạng và dấu của các ánh xạ.
:::

::: exercise exr:chcx-vector-square {level=1}
Cho $k$ là một trường và $\alpha, \beta \in k$. Cho $C^{p,q} = k$ với $p, q \in \{0, 1\}$ và $0$ trong các trường hợp khác, với mọi $d_I = \alpha$ và mọi $d_{II} = \beta$ bên trong hình vuông. Viết $\operatorname{Tot}(C)$, và chỉ ra rằng nó là acyclic đúng khi $(\alpha, \beta) \neq (0, 0)$.
:::

::: exercise exr:chcx-homotopy-cohomology {level=2}
Chứng minh @prop:chcx-homotopy-cohomology trong một phạm trù abel tùy ý. (Gợi ý: hợp thành $f - g = ds + sd$ với phép nhúng $Z^i(A) \to A^i$.)
:::

::: exercise exr:chcx-homotopy-equivalences {level=2}
Cho $f\colon A \to B$ và $g\colon B \to C$ là các cấu xạ phức.

1. Chỉ ra rằng nếu hai trong số $f$, $g$ và $gf$ là tương đương đồng luân, thì cấu xạ thứ ba cũng vậy.
2. Tìm $f$ và $g$ sao cho $gf = 1_A$ và $f$ không phải là một tương đương đồng luân.
:::

::: exercise exr:chcx-vector-spaces {level=2}
Cho $C$ là một phức các không gian vectơ trên một trường. Chỉ ra rằng trong phạm trù đồng luân, $C$ đẳng cấu với phức có các số hạng $H^i(C)$ và mọi vi phân bằng $0$. Suy ra rằng một tựa đẳng cấu giữa các phức các không gian vectơ là một tương đương đồng luân. (Gợi ý: chọn $C^i = B^i \oplus W^i \oplus L^i$ với $Z^i = B^i \oplus W^i$.)
:::

::: exercise exr:chcx-bounded-projective {level=2}
Cho $C$ là một phức acyclic các môđun xạ ảnh (@def:proj-projective) với $C^i = 0$ với mọi $i > n$. Bằng quy nạp giảm dần, chỉ ra rằng mọi $Z^i(C)$ là xạ ảnh và mọi dãy $0 \to Z^i(C) \to C^i \to Z^{i+1}(C) \to 0$ đều chẻ ra. Suy ra từ @exr:chcx-split rằng $C$ co rút được.
:::

::: exercise exr:chcx-signs {level=2}
Kiểm tra rằng $d^2 = 0$ trong phức Hom (@eq:chcx-hom-complex) và trong tích tensor (@eq:chcx-tensor).
:::

::: exercise exr:chcx-swap {level=2}
Cho $R$ giao hoán, và cho $A$ và $B$ là các phức các $R$-môđun. Chỉ ra rằng $a \otimes b \mapsto (-1)^{ij}\, b \otimes a$, với $a \in A^i$ và $b \in B^j$, là một đẳng cấu của các phức $A \otimes_R B \to B \otimes_R A$. Ánh xạ không có dấu có phải là một cấu xạ phức không?
:::

::: exercise exr:chcx-split {level=3}
Cho $C$ là một phức trong một phạm trù abel. Chỉ ra rằng $C$ co rút được đúng khi nó là acyclic và mọi phép nhúng $Z^i(C) \to C^i$ có một phép co rút $C^i \to Z^i(C)$.
:::

::: exercise exr:chcx-dual-snake {level=3}
Đọc @eq:chcx-snake-diagram trong $\mathcal{A}^{\mathrm{op}}$. Nó lại là một biểu đồ như trong @thm:chcx-snake, và cấu xạ nối $\delta'$ của nó là một cấu xạ $\ker c \to \operatorname{coker} a$ của $\mathcal{A}$. Chỉ ra rằng $\delta' = \delta$, không có dấu. (Gợi ý: viết khẳng định đối ngẫu của @eq:chcx-snake-rule với một đơn cấu $m\colon \operatorname{coker} a \to T$, và tính $m \delta p$.)
:::

::: exercise exr:chcx-two-totals {level=3}
Cho $k$ là một trường. Cho $C^{-i,i} = k$ với $i \geq 1$, $C^{-i,i+1} = k$ với $i \geq 0$, và $C^{p,q} = 0$ trong các trường hợp khác. Cho $d_I$ và $d_{II}$ là ánh xạ đồng nhất của $k$ ở mọi nơi mà cả hai đầu đều là $k$.

1. Vẽ $C$, và kiểm tra rằng mọi hàng đều khớp.
2. Chỉ ra rằng $\operatorname{Tot}^{\Pi}(C)$ là acyclic.
3. Chỉ ra rằng $H^1(\operatorname{Tot}^{\oplus}(C)) \cong k$. Chứng minh của @thm:chcx-acyclic-rows hỏng ở đâu?
:::

::: exercise exr:chcx-keeps-qis {level=3}
Cho $F\colon \mathcal{A} \to \mathcal{B}$ là một hàm tử cộng tính giữa các phạm trù abel, và giả sử $F$ gửi các tựa đẳng cấu đến các tựa đẳng cấu. Chỉ ra rằng $F$ là khớp.
:::

::: exercise exr:chcx-total-rank {level=4 source=walker2017}
Cho $k$ là một trường và $R = k[x_1, \dots, x_d]$. Cho $C$ là một phức bị chặn các $R$-môđun tự do có hạng hữu hạn, với đối đồng điều khác không và có số chiều hữu hạn trên $k$. Hạng toàn phần của $C$ là tổng các hạng của các số hạng của nó.

1. Cho $K_j$ là $R \xrightarrow{x_j} R$ ở các bậc $0$ và $1$. Chỉ ra rằng $K_1 \otimes_R \cdots \otimes_R K_d$ có hạng toàn phần $2^d$ và có đối đồng điều $k$ ở một bậc. (Gợi ý: dùng @cor:chcx-rows-qis.)
2. Chỉ ra rằng hạng toàn phần của mọi $C$ như vậy là chẵn khi $d \geq 1$. (Gợi ý: lấy tích tensor với trường phân thức.) Vậy nó ít nhất là $2$, và điều này giải quyết trường hợp $d = 1$.
3. Dự án. Hạng toàn phần có nhất thiết ít nhất là $2^d$ không? Đọc xem @walker2017 chứng minh điều gì cho các giải thức của môđun và @iyengarwalker2018 dựng điều gì cho các phức, và phát biểu cả hai kết quả với mọi giả thiết.
:::

::: exercise exr:chcx-complexity {level=4 source=dumasheckenbachsaunderswelker2003}
Dự án. @alg:chcx-cohomology cần dạng chuẩn Smith của các ma trận lớn, và trong các ví dụ từ tôpô phần lớn các phần tử của chúng bằng không.

1. Lấy phức của mọi tập con khác rỗng của $\{0, \dots, n\}$ có nhiều nhất $k + 1$ phần tử, với ánh xạ biên có các dấu đan xen. Chạy gói này với $n$ và $k$ tăng dần, và ghi lại thời gian và độ lớn của phần tử lớn nhất trong phép khử.
2. Thay vào đó, tính các hạng modulo một vài số nguyên tố. Chúng quyết định được điều gì, và điều gì còn để ngỏ?
3. Đọc @dumasheckenbachsaunderswelker2003 và so sánh các phương pháp của bài báo đó với phương pháp của bạn.
:::

::: exercise exr:chcx-compute-derivative {level=2 compute=true}
Cho $p$ là một số nguyên tố và $N \geq 1$. Đạo hàm gửi các đa thức bậc không quá $N$ trên $\mathbb{F}_p$ đến các dạng $g\,dx$ với $\deg g \leq N - 1$. Viết một chương trình tìm $\dim H^0$ và $\dim H^1$ từ hạng của ma trận modulo $p$. Lập bảng các giá trị với $p = 2, 3, 5$ và $N \leq 20$, đoán một công thức, và chứng minh nó.
:::

::: exercise exr:chcx-lean-homotopy {level=2 lean=true}
Mathlib có cấu trúc `Homotopy f g` cho các cấu xạ phức. Chứng minh rằng các cấu xạ đồng luân với nhau thì bằng nhau trên đồng điều.

```lean
import Mathlib

open CategoryTheory

example {V : Type*} [Category V] [Abelian V] {A B : CochainComplex V ℤ}
    (f g : A ⟶ B) (h : Homotopy f g) (i : ℤ) :
    HomologicalComplex.homologyMap f i = HomologicalComplex.homologyMap g i := by
  sorry
```
:::

::: lean exr:chcx-lean-homotopy
:::
