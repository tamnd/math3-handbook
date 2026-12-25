---
title: "Phức trong một phạm trù abel"
source: content/A10-homological-algebra/01-chain-complexes/02-chcx-complexes.md
source_hash: "69257e85"
translator: agent
reviewed_by: ""
---

## Phạm trù các phức

Trong cuốn sách này $\mathcal{A}$ là một phạm trù abel, chẳng hạn các môđun trái trên một vành. Định nghĩa đầu tiên cần ít hơn thế.

::: definition def:chcx-complex (Phức và cấu xạ phức)
Cho $\mathcal{A}$ là một [[additive-category|phạm trù cộng tính]]. Một **phức đối xích** $C$ trong $\mathcal{A}$ là một họ các vật $C^i$ và các cấu xạ $d^i\colon C^i \to C^{i+1}$, với mọi $i \in \mathbb{Z}$, sao cho $d^{i+1} d^i = 0$ với mọi $i$. Các $d^i$ là các *vi phân*. Một **cấu xạ phức** $f\colon A \to B$ là một họ các cấu xạ $f^i\colon A^i \to B^i$ với $f^{i+1} d_A^i = d_B^i f^i$ với mọi $i$. Các phức trong $\mathcal{A}$ và các cấu xạ của chúng lập thành một phạm trù $\mathsf{Ch}(\mathcal{A})$.
:::

::: lean def:chcx-complex
:::

Ta viết $d$ cho mọi vi phân, và khi đó hai điều kiện trở thành $d^2 = 0$ và $fd = df$. Ta viết $C^\bullet$ thay cho $C$ khi cần chú ý đến các bậc. Vi phân tăng bậc lên $1$. Một phức xích, như trong A6, có $d_i\colon C_i \to C_{i-1}$ và giảm bậc. Ta đọc nó như một phức đối xích theo quy tắc
$$ C^i = C_{-i} . $$ {#eq:chcx-index}
Vậy tam giác đặc có mặt ở bậc $-2$, các cạnh ở bậc $-1$ và các đỉnh ở bậc $0$. Từ đây trở đi, *phức* có nghĩa là phức đối xích.

Một phức *bị chặn dưới* khi $C^i = 0$ với mọi $i$ đủ nhỏ, *bị chặn trên* khi $C^i = 0$ với mọi $i$ đủ lớn, và *bị chặn* khi cả hai điều này đúng. Các phạm trù con đầy tương ứng là $\mathsf{Ch}^+(\mathcal{A})$, $\mathsf{Ch}^-(\mathcal{A})$ và $\mathsf{Ch}^b(\mathcal{A})$. Một vật $M$ của $\mathcal{A}$ cũng là một phức, với $M$ ở bậc $0$ và $0$ ở mọi bậc khác.

## Đối đồng điều

::: definition def:chcx-cohomology (Đối đồng điều của một phức)
Cho $C$ là một phức trong một phạm trù abel. Các *đối chu trình* và các *đối bờ* bậc $i$ là các vật con
$$ Z^i(C) = \ker d^i, \qquad B^i(C) = \operatorname{im} d^{i-1} $$
của $C^i$. Vì $d^i d^{i-1} = 0$, ta có $B^i(C) \subseteq Z^i(C)$. *Đối đồng điều* của $C$ ở bậc $i$ là $H^i(C) = Z^i(C)/B^i(C)$. Phức $C$ là một **phức acyclic** khi nó khớp ở mọi bậc, tức là khi mọi nhóm đồng điều (hay đối đồng điều) đều bằng không: $H^i(C) = 0$ với mọi $i$.
:::

::: lean def:chcx-cohomology
:::

Vậy $C$ là acyclic đúng khi nó là một dãy khớp. Với một phức xích, $H_i(C) = H^{-i}(C)$. Một cấu xạ $f\colon A \to B$ gửi $Z^i(A)$ vào $Z^i(B)$ và $B^i(A)$ vào $B^i(B)$, nên nó cảm sinh $H^i(f)\colon H^i(A) \to H^i(B)$, và $H^i$ là một hàm tử cộng tính $\mathsf{Ch}(\mathcal{A}) \to \mathcal{A}$. @fig:chcx-anatomy cho thấy các phần nằm trong nhau như thế nào. Chúng được nối với nhau bởi các dãy khớp ngắn
$$ 0 \to Z^i(C) \to C^i \to B^{i+1}(C) \to 0, \qquad 0 \to B^i(C) \to Z^i(C) \to H^i(C) \to 0 . $$ {#eq:chcx-two-sequences}

::: figure fig:chcx-anatomy {fig=a10-chcx-anatomy width=0.95}
Ba số hạng của một phức. Mỗi thanh là một vật $C^i$. Các đối bờ $B^i$ nằm trong các đối chu trình $Z^i$, và phần có màu giữa chúng là đối đồng điều $H^i$. Vi phân triệt tiêu $Z^i$ và gửi phần còn lại của $C^i$ lên $B^{i+1}$.
:::

Đối đồng điều cũng là một hạt nhân. Vi phân cảm sinh một cấu xạ $C^i/B^i(C) \to Z^{i+1}(C)$, và dãy
$$ 0 \to H^i(C) \to C^i/B^i(C) \to Z^{i+1}(C) \to H^{i+1}(C) \to 0 $$ {#eq:chcx-four-term}
là khớp. Hạt nhân của cấu xạ ở giữa là $Z^i(C)/B^i(C)$, ảnh của nó là $B^{i+1}(C)$, và đối hạt nhân của nó là $Z^{i+1}(C)/B^{i+1}(C)$. Trong phạm trù đối, hạt nhân và đối hạt nhân đổi chỗ cho nhau. Vậy $H^i(C)$ là cùng một vật, dù ta tính nó trong $\mathcal{A}$ hay trong $\mathcal{A}^{\mathrm{op}}$, và mọi khẳng định về đối đồng điều đều có một khẳng định đối ngẫu.

::: example ex:chcx-small (Một phức có ba số hạng)
Cho $C$ là $0 \to \mathbb{Z} \to \mathbb{Z}^2 \to \mathbb{Z} \to 0$ ở các bậc $0, 1, 2$, với $d(n) = (2n, 2n)$ và $d(u, v) = 3u - 3v$. Khi đó $d^2 = 0$. $Z^0 = 0$, nên $H^0 = 0$. $Z^1$ gồm các $(u, u)$ và $B^1$ gồm các $(2n, 2n)$, nên $H^1 \cong \mathbb{Z}/2$. Ở bậc $2$, $H^2 = \mathbb{Z}/3$.
:::

## Hạt nhân và tính khớp ở từng bậc

::: proposition prop:chcx-abelian (Các phức lập thành một phạm trù abel)
Cho $\mathcal{A}$ là abel. Khi đó $\mathsf{Ch}(\mathcal{A})$ là abel. Hạt nhân, đối hạt nhân và song tích được lấy ở từng bậc. Một dãy $A \to B \to C$ các phức là khớp đúng khi $A^i \to B^i \to C^i$ khớp với mọi $i$.
:::

::: proof
Các cấu xạ được cộng ở từng bậc, và song tích có các số hạng $A^i \oplus B^i$. Cho $f\colon A \to B$ là một cấu xạ, và cho $k^i\colon K^i \to A^i$ là một hạt nhân của $f^i$. Khi đó $f^{i+1} d k^i = d f^i k^i = 0$, nên có duy nhất một $d_K\colon K^i \to K^{i+1}$ với $k^{i+1} d_K = d k^i$. Vì $k\, d_K d_K = d^2 k = 0$ và $k$ là đơn cấu ở từng bậc, $K$ là một phức. Một cấu xạ $h\colon X \to A$ với $fh = 0$ phân tích ở từng bậc qua một $u^i\colon X^i \to K^i$ duy nhất. Các $u^i$ giao hoán với các vi phân, vì $k$ là đơn cấu. Vậy $K$ là một hạt nhân của $f$. Lập luận đối ngẫu cho các đối hạt nhân.

Nếu $f$ là đơn cấu trong $\mathsf{Ch}(\mathcal{A})$ thì hạt nhân của nó là $0$, nên mỗi $f^i$ là đơn cấu, và $f^i$ là hạt nhân của đối hạt nhân của nó. Vì cả hai được lấy ở từng bậc, $f$ là hạt nhân của đối hạt nhân của nó. Khẳng định đối ngẫu đúng cho một toàn cấu. Vậy $\mathsf{Ch}(\mathcal{A})$ là abel. Ảnh là hạt nhân của đối hạt nhân, nên ảnh cũng được lấy ở từng bậc, và tính khớp so sánh một ảnh với một hạt nhân.
:::

::: lean prop:chcx-abelian
:::

## Đặc trưng Euler và cách tính

Một số con số không cần đến chính đối đồng điều. Giả sử $\lambda$ gán cho mỗi vật của $\mathcal{A}$ một phần tử của một nhóm abel, sao cho $\lambda(M) = \lambda(M') + \lambda(M'')$ với mọi dãy khớp ngắn $0 \to M' \to M \to M'' \to 0$. Các ví dụ là số chiều trên các không gian vectơ hữu hạn chiều, và hạng trên các nhóm abel hữu hạn sinh.

::: proposition prop:chcx-euler (Đặc trưng Euler) {lean="none: phát biểu dùng đặc trưng Euler của một phức, mà Mathlib không có"}
Cho $C$ là một phức bị chặn. Khi đó $\sum_i (-1)^i \lambda(C^i) = \sum_i (-1)^i \lambda(H^i(C))$.
:::

::: proof
Theo @eq:chcx-two-sequences, $\lambda(C^i) = \lambda(B^i) + \lambda(H^i) + \lambda(B^{i+1})$. Trong tổng đan dấu, mỗi $\lambda(B^i)$ xuất hiện một lần với dấu $(-1)^i$ và một lần với dấu $(-1)^{i-1}$. Các số hạng này triệt tiêu nhau.
:::

Với tam giác, điều này cho $3 - 3 + 1 = 1$. Với các ma trận nguyên, @prop:exsq-homology-smith của A6 trở thành thuật toán sau.

::: algorithm alg:chcx-cohomology (Đối đồng điều của một phức các nhóm tự do)
Đầu vào: một phức bị chặn với $C^i = \mathbb{Z}^{n_i}$ và các ma trận nguyên $d^i$. Đầu ra: các nhóm $H^i(C)$.

1. Với mỗi $i$, tìm hạng $r_i$ và các phần tử khác không trên đường chéo $s_1, \dots, s_{r_i}$ của dạng chuẩn Smith của $d^i$.
2. Trả về $H^{i+1}(C) = \mathbb{Z}^{\,n_{i+1} - r_{i+1} - r_i} \oplus \mathbb{Z}/s_1 \oplus \cdots \oplus \mathbb{Z}/s_{r_i}$ với mỗi $i$.
:::

```go file=examples/A10/chcx/chcx.go region=cohomology
h := make(map[int]Group)
rank, torsion := 0, []int64(nil) // of the differential into degree i
for i := c.Low; i <= c.High(); i++ {
    r, t := smithData(c.D(i))
    h[i] = Group{Rank: c.Dim(i) - r - rank, Torsion: torsion}
    rank, torsion = r, t
}
```

::: check chk:chcx-complexes
1. Một phức xích có $C_2 = \mathbb{Z}$, $C_1 = \mathbb{Z}^2$ và $C_0 = \mathbb{Z}$. Các nhóm này nằm ở những bậc nào khi ta đọc nó như một phức đối xích?
2. Một phức các không gian vectơ có các số hạng $k^2 \to k^5 \to k^2$ ở các bậc $0, 1, 2$, và $H^0 = H^2 = 0$. Số chiều của $H^1$ là bao nhiêu?
3. Vì sao $H^i(C)$ là một thương của $Z^i(C)$ và là một vật con của $C^i/B^i(C)$?
:::
