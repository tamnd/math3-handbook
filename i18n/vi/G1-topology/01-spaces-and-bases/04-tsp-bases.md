---
title: Cơ sở
source: content/G1-topology/01-spaces-and-bases/04-tsp-bases.md
source_hash: "c5581558"
translator: agent
reviewed_by: ""
---

Một tôpô thường có quá nhiều tập mở để liệt kê. Trong một không gian mêtric, mỗi tập mở là một hợp của các hình cầu, và các hình cầu đủ để mô tả tôpô.

::: definition def:tsp-basis (Cơ sở)
Cho $X$ là một tập. Một **cơ sở** của một tôpô trên $X$ là một họ $\mathcal{B}$ các tập con của $X$ có hai tính chất.

1. Mỗi $x \in X$ nằm trong một $B \in \mathcal{B}$ nào đó.
2. Nếu $x \in B_1 \cap B_2$ với $B_1, B_2 \in \mathcal{B}$, thì có một $B_3 \in \mathcal{B}$ với $x \in B_3 \subseteq B_1 \cap B_2$.

Tôpô sinh bởi $\mathcal{B}$ có các tập mở là các tập $U$ sao cho với mỗi $x \in U$ có một $B \in \mathcal{B}$ với $x \in B \subseteq U$.
:::

::: lean def:tsp-basis
:::

Tính chất 2 là hình ảnh của @fig:tsp-basis-criterion.

::: figure fig:tsp-basis-criterion {fig=g1-tsp-basis-criterion width=0.5}
Một điểm $x$ nằm trong hai tập cơ sở $B_1$ và $B_2$, và một tập cơ sở thứ ba $B_3$ chứa $x$ và nằm trong $B_1 \cap B_2$.
:::

::: theorem thm:tsp-basis-criterion (Tiêu chuẩn cơ sở) {lean="none: thư viện này chỉ có một chiều của tiêu chuẩn, chưa có chiều ngược lại và chưa có tôpô sinh bởi một cơ sở"}
1. Cho $\mathcal{B}$ là một cơ sở. Tôpô sinh bởi $\mathcal{B}$ là một tôpô, và các tập mở của nó là các hợp của các phần tử của $\mathcal{B}$.
2. Cho $(X, \mathcal{T})$ là một không gian và $\mathcal{B} \subseteq \mathcal{T}$. Khi đó $\mathcal{B}$ là một cơ sở sinh ra $\mathcal{T}$ đúng khi với mỗi $U \in \mathcal{T}$ và mỗi $x \in U$ có một $B \in \mathcal{B}$ với $x \in B \subseteq U$.
:::

::: proof
Với phần 1, tập rỗng mở vì nó không có điểm nào, và $X$ mở theo tính chất 1. Một hợp của các tập mở là mở: một điểm của hợp nằm trong một trong các tập đó, và một tập cơ sở quanh nó nằm trong tập đó. Cho $U$ và $V$ mở và $x \in U \cap V$. Chọn $B_1, B_2 \in \mathcal{B}$ với $x \in B_1 \subseteq U$ và $x \in B_2 \subseteq V$. Tính chất 2 cho $B_3$ với $x \in B_3 \subseteq U \cap V$. Mỗi $B \in \mathcal{B}$ là mở, vì chính $B$ dùng được cho mỗi điểm của nó. Vậy các hợp của các tập cơ sở là mở. Mỗi tập mở $U$ là hợp của các tập cơ sở được chọn quanh các điểm của nó.

Với phần 2, nếu $\mathcal{B}$ sinh ra $\mathcal{T}$, điều kiện chính là định nghĩa. Ngược lại, giả sử có điều kiện. Với $U = X$ nó cho tính chất 1, và với tập mở $U = B_1 \cap B_2$ nó cho tính chất 2. Theo điều kiện, mỗi $U \in \mathcal{T}$ mở trong tôpô sinh bởi $\mathcal{B}$. Mỗi tập mở trong tôpô đó là một hợp của các phần tử của $\mathcal{B} \subseteq \mathcal{T}$, nên nó thuộc $\mathcal{T}$.
:::

Các hình cầu của một không gian mêtric tạo thành một cơ sở của tôpô của nó. Các hình cầu có bán kính hữu tỉ $1/m$ cũng vậy. Các khoảng mở có hai đầu mút hữu tỉ tạo thành một cơ sở đếm được của $\mathbb{R}$. Các tập $\{x\}$ tạo thành một cơ sở của tôpô rời rạc. Trong một không gian hữu hạn, các tập mở nhỏ nhất $U_x$ của @sec:tsp-closed tạo thành một cơ sở, vì mỗi tập mở $U \ni x$ chứa $U_x$.

## Đếm các tôpô hữu hạn

Một tôpô trên một tập hữu hạn được xác định bởi các tập $U_x$ của nó, vì chúng tạo thành một cơ sở. Chúng tuân theo hai quy tắc: $x \in U_x$, và nếu $y \in U_x$ thì $U_y \subseteq U_x$, vì $U_x$ là một tập mở chứa $y$. Ngược lại, các tập tuân theo hai quy tắc này là các tập mở nhỏ nhất của tôpô mà chúng sinh ra khi làm một cơ sở. Vậy một tôpô trên các điểm $0, \dots, n - 1$ là một cách chọn các tập $U_x$ thỏa hai quy tắc đó.

Chương trình xây dựng chúng mỗi lần một điểm. Một tôpô trên các điểm $0, \dots, k$ cảm sinh một tôpô trên $0, \dots, k - 1$, với $U_y \setminus \{k\}$ thay cho $U_y$. Khi đã có không gian nhỏ hơn, điểm mới $k$ được xác định bởi hai tập. Tập $S = U_k \setminus \{k\}$ là một hợp của các tập $U_y$, nên nó mở. Tập $T$ gồm các điểm cũ $y$ với $k \in U_y$ là đóng, vì $y \in T$ và $y \in U_z$ cho $k \in U_z$. Ngoài ra $U_k \subseteq U_y$ với $y \in T$, nên $S \subseteq U_y$.

::: algorithm alg:tsp-count (Đếm các tôpô trên $n$ điểm)
1. cho $n$, bắt đầu với không gian không có điểm nào
2. với $k = 0, \dots, n - 1$, thay mỗi không gian trên $0, \dots, k - 1$ bằng các mở rộng của nó:
3. | với mỗi tập mở $S$ và mỗi tập đóng $T$ với $S \subseteq U_y$ với mọi $y \in T$
4. | | đặt $U_k = S \cup \{k\}$, và thêm $k$ vào $U_y$ với mỗi $y \in T$
5. trả về số không gian trên $n$ điểm
:::

Mỗi tôpô trên $n$ điểm xuất hiện đúng một lần, từ các tôpô trên các điểm đầu tiên của nó. Hàm Go làm bước 3 và 4. Nó đi qua các không gian theo thứ tự ưu tiên chiều sâu và đếm chúng, nên nó không lưu danh sách nào:

```go file=examples/G1/finitetop/finitetop.go region=extend
for _, S := range opens {
    for _, T := range closeds {
        ok := true
        for y := 0; y < n && ok; y++ {
            if T>>y&1 == 1 && S&^s.U[y] != 0 {
                ok = false
            }
        }
        if !ok {
            continue
        }
        u := make([]uint32, n+1)
        for y := 0; y < n; y++ {
            u[y] = s.U[y]
            if T>>y&1 == 1 {
                u[y] |= 1 << n
            }
        }
        u[n] = S | 1<<n
        f(Space{N: n + 1, U: u})
    }
}
```

Các số đếm với $n = 0, \dots, 7$ là 1, 1, 4, 29, 355, 6942, 209 527 và 9 535 241 (@fig:tsp-count). Chưa ai biết một công thức đóng cho các số này.

::: figure fig:tsp-count {fig=g1-tsp-count width=0.8}
Số $T(n)$ các tôpô trên $n$ điểm, trên thang lôgarit cơ số 10. Các số đếm lấy từ chương trình Go của mục này.
:::

## Tôpô mịn hơn

::: definition def:tsp-finer (Tôpô mịn hơn)
Cho $\mathcal{T}$ và $\mathcal{T}'$ là các tôpô trên $X$. Khi đó $\mathcal{T}'$ **mịn hơn** $\mathcal{T}$, và $\mathcal{T}$ **thô hơn** $\mathcal{T}'$, khi $\mathcal{T} \subseteq \mathcal{T}'$. Nó **mịn hơn thực sự** khi thêm vào đó $\mathcal{T} \ne \mathcal{T}'$.
:::

::: lean def:tsp-finer
:::

Tôpô rời rạc là tôpô mịn nhất trên $X$, và tôpô thô là tôpô thô nhất.

::: proposition prop:tsp-finer-bases (So sánh qua cơ sở)
Cho $\mathcal{B}$ và $\mathcal{B}'$ là các cơ sở sinh ra $\mathcal{T}$ và $\mathcal{T}'$. Khi đó $\mathcal{T}'$ mịn hơn $\mathcal{T}$ đúng khi với mỗi $B \in \mathcal{B}$ và mỗi $x \in B$ có một $B' \in \mathcal{B}'$ với $x \in B' \subseteq B$.
:::

::: proof
Nếu $\mathcal{T} \subseteq \mathcal{T}'$, thì mỗi $B \in \mathcal{B}$ thuộc $\mathcal{T}'$, và phần 2 của @thm:tsp-basis-criterion cho $B'$. Ngược lại, cho $U \in \mathcal{T}$ và $x \in U$. Chọn $B \in \mathcal{B}$ với $x \in B \subseteq U$, rồi chọn $B'$ với $x \in B' \subseteq B$. Vậy $U \in \mathcal{T}'$.
:::

Trong $\mathbb{R}^2$, các hình tròn mở và các hình vuông mở cho cùng một tôpô, vì mỗi hình tròn quanh một điểm chứa một hình vuông quanh điểm đó, và mỗi hình vuông chứa một hình tròn.

::: example ex:tsp-sorgenfrey (Đường thẳng Sorgenfrey)
Các khoảng nửa mở $[a, b)$ với $a < b$ tạo thành một cơ sở trên $\mathbb{R}$: giao của hai khoảng như vậy là rỗng hoặc lại có dạng này. **Đường thẳng Sorgenfrey** $\mathbb{R}_{\ell}$ là $\mathbb{R}$ với tôpô mà chúng sinh ra. Nó mịn hơn thực sự tôpô chuẩn. Với $x \in (a, b)$, khoảng $[x, b)$ chứa $x$ và nằm trong $(a, b)$, nên $\mathbb{R}_{\ell}$ mịn hơn theo @prop:tsp-finer-bases. Tập $[0, 1)$ mở trong $\mathbb{R}_{\ell}$ nhưng không mở trong $\mathbb{R}$, vì không có khoảng mở nào quanh $0$ nằm trong nó (@fig:tsp-sorgenfrey).
:::

::: figure fig:tsp-sorgenfrey {fig=g1-tsp-sorgenfrey width=0.6}
Phía trên: khoảng nửa mở $[x, b)$ nằm trong khoảng mở $(a, b)$. Phía dưới: mỗi khoảng mở $(a', b')$ quanh $x$ có các điểm nằm bên trái $x$, ngoài $[x, x + \varepsilon)$.
:::

Tôpô càng mịn thì càng có nhiều tập mở và càng ít dãy hội tụ. @fig:tsp-comparison so sánh sáu tôpô trên $\mathbb{R}$. Tôpô đối hữu hạn thô hơn tôpô chuẩn, vì các tập hữu hạn đóng trong $\mathbb{R}$, và thô hơn tôpô đối đếm được. Tôpô đối đếm được không so sánh được với tôpô chuẩn: $(0, 1)$ chỉ mở trong tôpô chuẩn, còn $\mathbb{R} \setminus \mathbb{Q}$ chỉ mở trong tôpô đối đếm được. Cũng vậy, nó không so sánh được với $\mathbb{R}_{\ell}$, vì mỗi $[x, x + \varepsilon)$ chứa các số hữu tỉ.

::: figure fig:tsp-comparison {fig=g1-tsp-comparison width=0.6}
Sáu tôpô trên $\mathbb{R}$, tôpô mịn hơn nằm cao hơn. Một đoạn thẳng nối hai tôpô khi tôpô phía trên mịn hơn thực sự tôpô phía dưới, và không có tôpô nào của sơ đồ nằm giữa chúng.
:::

::: check chk:tsp-bases
1. Họ các khoảng mở $(a, b)$ với $b - a < 1$ có phải là một cơ sở của tôpô chuẩn trên $\mathbb{R}$ không?
2. Các đoạn $[a, b]$ với $a < b$ có tạo thành một cơ sở trên $\mathbb{R}$ không? Các đoạn $[a, b]$ với $a \le b$ thì sao?
3. Chứng tỏ rằng mỗi tập $[a, b)$ đóng trong $\mathbb{R}_{\ell}$.
:::
