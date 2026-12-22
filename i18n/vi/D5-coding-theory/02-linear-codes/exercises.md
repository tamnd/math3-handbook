---
title: "Bài tập"
source: content/D5-coding-theory/02-linear-codes/exercises.md
source_hash: "10bb9c9c"
translator: agent
reviewed_by: ""
---

::: exercise exr:lcod-min-distance {level=1}
Một mã nhị phân được sinh bởi $1110100$, $0111010$ và $0011101$. Liệt kê các từ của nó và tìm $[n, k, d]$. Nó phát hiện và sửa được bao nhiêu lỗi? Những tập nào gồm ba vị trí không phải là tập thông tin?
:::

::: exercise exr:lcod-repetition-dual {level=1}
Cho $n \ge 2$. Chứng minh rằng mã đối ngẫu của mã lặp nhị phân độ dài $n$ là mã trọng số chẵn. Cho các ma trận sinh và ma trận kiểm tra của cả hai mã. Mã đối ngẫu của mã $\{aa \dots a : a \in \mathbb{F}_q\}$ là gì?
:::

::: exercise exr:lcod-count-four-two {level=1}
Dùng @eq:lcod-count để chỉ ra rằng có 35 mã nhị phân $[4, 2]$. Bao nhiêu mã trong đó chứa $1111$? Bao nhiêu mã chứa một từ trọng số 1? Chứng minh rằng 13 mã trong đó có $d = 2$, và không mã nào có $d = 3$.
:::

::: exercise exr:lcod-tetracode-syndrome {level=1}
Chứng minh rằng 8 từ trọng số 1 là đại diện của 8 lớp kề khác $C$ của tetracode. Giải mã $(2, 0, 1, 2)$ và $(1, 2, 1, 0)$ bằng ma trận kiểm tra @eq:lcod-tetracode-check.
:::

::: exercise exr:lcod-min-weight {level=2}
Cho $c$ là một từ mã của một mã tuyến tính $C$. Chứng minh rằng với mỗi $w$, số từ mã ở khoảng cách $w$ tính từ $c$ bằng số từ mã trọng số $w$. Suy ra @thm:lcod-min-weight. Tìm một mã không tuyến tính có $0 \in C$ mà khoảng cách tối thiểu không bằng trọng số khác không nhỏ nhất của nó.
:::

::: exercise exr:lcod-columns {level=2}
Cho $H$ là một ma trận kiểm tra có $r$ hàng của một mã tuyến tính $C \ne \{0\}$. Từ @thm:lcod-columns suy ra rằng $d \ge 3$ khi và chỉ khi không cột nào là bội của một cột khác và không cột nào bằng không. Chứng minh rằng khi đó $n \le (q^r - 1)/(q - 1)$.
:::

::: exercise exr:lcod-double-dual {level=2}
Cho $C$ và $D$ là các mã tuyến tính độ dài $n$ trên $\mathbb{F}_q$. Chứng minh rằng $(C + D)^{\perp} = C^{\perp} \cap D^{\perp}$ và $(C \cap D)^{\perp} = C^{\perp} + D^{\perp}$.
:::

::: exercise exr:lcod-even-weights {level=2}
Chứng minh rằng mọi trọng số của một mã tự trực giao trên $\mathbb{F}_3$ chia hết cho 3. Kiểm tra điều này với tetracode. Cùng chứng minh đó có đúng trên $\mathbb{F}_5$ không?
:::

::: exercise exr:lcod-half-weights {level=2}
Cho $C$ là một mã nhị phân $[n, k, d]$ với $k \ge 1$. Chứng minh rằng hoặc mọi từ mã có trọng số chẵn, hoặc đúng một nửa trong số chúng có trọng số chẵn. Chứng minh rằng ở mỗi vị trí, hoặc mọi từ mã có chữ số 0, hoặc đúng một nửa trong số chúng có chữ số 1. Suy ra rằng $d \le n 2^{k-1}/(2^k - 1)$, và tìm một mã đạt dấu bằng với $k = 3$.
:::

::: exercise exr:lcod-information-sets {level=2}
Cho $C$ là một mã $[n, k, d]_q$. Chứng minh rằng mọi tập gồm $n - d + 1$ vị trí chứa một tập thông tin, và có một tập gồm $n - d$ vị trí không chứa tập thông tin nào.
:::

::: exercise exr:lcod-standard-array {level=2 compute=true}
Cho $C$ là mã sinh bởi $100011$, $010101$ và $001110$. Lập bảng chuẩn của nó bằng `StandardArray` trong `examples/D5/linear`. Giải mã cả 64 từ bằng bảng và so sánh với một phép tìm kiếm trên các từ mã. Với bao nhiêu từ thì từ mã gần nhất là duy nhất?
:::

::: exercise exr:lcod-lean-difference {level=2 lean=true}
Trong Lean 4 với Mathlib, cho $C$ là một `Submodule F (Fin n → F)`. Chứng minh rằng khoảng cách của hai từ là trọng số của hiệu của chúng (`hammingDist_eq_hammingNorm`). Chứng minh rằng khoảng cách của hai từ mã khác nhau là trọng số của một từ mã khác không.
:::

::: exercise exr:lcod-syndrome-decoding {level=3}
Một từ của một mã nhị phân $C$ được gửi qua kênh nhị phân đối xứng với $0 < p < 1/2$. Chứng minh rằng $D$ trả về đúng từ đó với xác suất $\sum_e p^{\operatorname{wt}(e)} (1 - p)^{n - \operatorname{wt}(e)}$, tổng lấy trên các đại diện đã chọn. Chứng minh rằng không bộ giải mã nào có trung bình của xác suất này trên mọi từ mã lớn hơn.
:::

::: exercise exr:lcod-random-contains {level=3}
Chứng minh lại @prop:lcod-random-contains bằng một song ánh giữa các mã $[n, k]_q$ chứa $v$ và các không gian con có số chiều $k - 1$ của $\mathbb{F}_q^n / \langle v \rangle$. Cho $u$ và $v$ độc lập tuyến tính và $2 \le k < n$. Tìm $\mathbb{P}(u, v \in C)$, và chứng minh rằng nó nhỏ hơn $\mathbb{P}(u \in C) \, \mathbb{P}(v \in C)$.
:::

::: exercise exr:lcod-self-dual-ones {level=3}
Chứng minh rằng một mã nhị phân tự đối ngẫu có độ dài chẵn và chứa $11 \dots 1$. Chứng minh rằng độ dài của nó chia hết cho 4 nếu mọi trọng số của nó chia hết cho 4.
:::

::: exercise exr:lcod-hardness {level=4 source=berlekamp1978}
Trong bài toán ghép bộ ba, ta có ba tập rời nhau $X$, $Y$, $Z$, mỗi tập gồm $m$ phần tử, và một tập $T$ các bộ ba trong $X \times Y \times Z$. Câu hỏi là có $m$ bộ ba nào trong số đó chứa mỗi phần tử trong $3m$ phần tử đúng một lần hay không. Bài toán này là NP-đầy đủ [@karp1972; @garey1979]. Dùng nó để chứng minh @prop:lcod-hard.
:::
