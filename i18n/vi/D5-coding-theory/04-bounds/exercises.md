---
title: "Bài tập"
source: content/D5-coding-theory/04-bounds/exercises.md
source_hash: "80fc81dd"
translator: agent
reviewed_by: ""
---

::: exercise exr:cbd-singleton-743 {level=1}
So sánh mã $[7, 4, 3]$ với cận Singleton. Với $n = 7$ và $k = 4$, số $d$ lớn nhất mà cận cho phép là bao nhiêu? Chứng minh rằng không mã tuyến tính nhị phân nào đạt được nó.
:::

::: exercise exr:cbd-hamming-ten {level=1}
Tính các cận Hamming cho $A_2(10, 5)$, $A_2(11, 6)$ và $A_3(10, 5)$. Trong hai cận đầu, cận nào tốt hơn cho $A_2(10, 5)$?
:::

::: exercise exr:cbd-plotkin-eight {level=1}
Tính cận Plotkin cho $A_2(8, 5)$. Cải thiện nó bằng một phép đổi độ dài, và tìm một mã đạt cận mới.
:::

::: exercise exr:cbd-exact-distance {level=2}
Cho $1 \le d \le n$. Chứng minh rằng có một mã độ dài $n$ trên $q$ chữ cái với $A_q(n, d)$ từ và khoảng cách tối thiểu đúng bằng $d$.
:::

::: exercise exr:cbd-singleton {level=2}
Chứng minh lại @thm:cbd-singleton từ @lem:cbd-change-length. Với các mã tuyến tính, hãy đưa ra một chứng minh thứ ba bằng một ma trận kiểm tra.
:::

::: exercise exr:cbd-hamming {level=2}
Chứng minh rằng một mã $C$ có dấu bằng trong cận Hamming khi và chỉ khi mọi từ có khoảng cách nhiều nhất $t$ đến đúng một từ mã. Chứng minh rằng một mã như vậy có ít nhất hai từ thì có khoảng cách tối thiểu $2t + 1$, nên một mã hoàn hảo không bao giờ có khoảng cách tối thiểu chẵn.
:::

::: exercise exr:cbd-mds-dual {level=2}
Chứng minh @prop:cbd-mds-dual mà không dùng ma trận. Giả sử $C^{\perp}$ chứa một từ khác không có trọng số nhiều nhất $k$, và dùng một tập thông tin của $C$ chứa giá của từ đó.
:::

::: exercise exr:cbd-binary-mds {level=2}
Cho $3 \le d \le n - 1$. Chứng minh rằng $A_2(n, d) \le 2^{n - d}$, nên ở đây không mã nhị phân nào đạt cận Singleton, dù tuyến tính hay không. Hãy bắt đầu với ba từ độ dài $d + 1$.
:::

::: exercise exr:cbd-plotkin-even {level=2}
Cho $d \le n < 2d$. Chứng minh rằng $A_2(n, d) \le 2 \lfloor d/(2d - n) \rfloor$. Với một số lẻ $M$ từ, hãy dùng sự kiện một cột tách được nhiều nhất $(M^2 - 1)/4$ cặp. Tìm $A_2(7, 5)$ và $A_2(8, 6)$.
:::

::: exercise exr:cbd-clique {level=2 compute=true}
Tính $A_2(n, 3)$ với $3 \le n \le 7$ bằng `LargestCode` từ `examples/D5/bounds`. So sánh các giá trị này với các cận Singleton, Hamming và Plotkin. Sau đó chứng minh bằng tay cả năm cận trên bằng $A_2(n, 3) = A_2(n + 1, 4)$, @exr:cbd-plotkin-even và @prop:cbd-plotkin-2d.
:::

::: exercise exr:cbd-lean-singleton {level=2 lean=true}
Phát biểu và chứng minh cận Singleton trong Lean 4 với Mathlib. Dùng `Fin q` làm bảng chữ cái và `hammingDist`, và áp dụng `Fintype.card_le_of_injective` cho ánh xạ giữ lại $n - d + 1$ tọa độ đầu.
:::

::: exercise exr:cbd-plotkin {level=3}
Cho $C$ là một mã có $M \ge 2$ từ, với mọi khoảng cách ít nhất là $d > \theta n$ và với $M = d/(d - \theta n)$. Chứng minh rằng hai từ khác nhau bất kỳ có khoảng cách đúng bằng $d$, và tại mỗi tọa độ, mỗi chữ cái xuất hiện trong đúng $M/q$ từ mã.
:::

::: exercise exr:cbd-varshamov {level=3}
Cho $d \ge 4$ chẵn, $d \le n$ và $1 \le k \le n - 2$. Chứng minh rằng có một mã nhị phân $[n, k]$ với khoảng cách tối thiểu ít nhất $d$ nếu $V_2(n - 2, d - 3) < 2^{n - 1 - k}$. Chứng minh rằng điều kiện này yếu hơn @eq:cbd-varshamov, và so sánh hai điều kiện với $n = 8$, $k = 4$, $d = 4$.
:::

::: exercise exr:cbd-random-linear {level=3}
Cho $G$ là một ma trận cỡ $k \times n$ ngẫu nhiên phân phối đều trên $\mathbb{F}_q$ và $1 \le d_0 \le n$. Chặn trên xác suất để có một $m \ne 0$ với $\operatorname{wt}(mG) < d_0$. Suy ra rằng có một mã $[n, k]_q$ với khoảng cách tối thiểu ít nhất $d_0$ nếu $(q^k - 1) V_q(n, d_0 - 1) < q^n$. Điều kiện này yếu hơn hay mạnh hơn điều kiện trong @prop:cbd-random-linear?
:::

::: exercise exr:cbd-asymptotic {level=3}
Chứng minh @eq:cbd-large-q với $0 < \delta < 1$ và mọi $q > 1/(1 - \delta)$, và tìm $\lim_{q \to \infty} \alpha_q(\delta)$. Chứng minh thêm rằng $\alpha_q(\delta) = 0$ khi $\theta \le \delta < 1$.
:::

::: exercise exr:cbd-singleton-paper {level=4 source=singleton1964}
Cho $C$ là một mã độ dài $n$ trên $q$ chữ cái với $q^k$ từ và khoảng cách tối thiểu $n - k + 1$, tuyến tính hay không.

1. Chứng minh rằng tại $k$ vị trí bất kỳ, mỗi từ độ dài $k$ xuất hiện trong đúng một từ mã.
2. Chứng minh rằng $n \le q + 1$ nếu $k = 2$, và $n \le q + k - 1$ nếu $k \ge 2$.
3. Cho $C$ tuyến tính trên $\mathbb{F}_q$, và đặt $d = n - k + 1$. Chứng minh rằng $C$ có đúng $\binom{n}{d} (q - 1)$ từ có trọng số $d$. Kiểm tra điều này với tetracode.
:::
