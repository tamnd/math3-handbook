---
title: "Khung trải"
source: content/G25-incidence-geometry-and-buildings/03-projective-space-axioms/07-vebl-spreads.md
source_hash: "1cd4b349"
translator: agent
reviewed_by: ""
---

Ta trở lại với mười lăm nữ sinh. Mỗi ngày của lời giải là một tập năm đường thẳng của $\mathbf{P}^3(\mathbb{F}_2)$ phủ mỗi điểm đúng một lần. Hai đường thẳng của một mặt phẳng luôn cắt nhau, nên trong một mặt phẳng không có tập như vậy. Tập như vậy tồn tại với những không gian nào? Trong ngôn ngữ vectơ, ta muốn chia các vectơ khác không thành các không gian con.

::: definition def:vebl-spread (Khung trải gồm các không gian con) {lean="none: Mathlib has no spreads of a vector space; the tie waits for Math3/G25/Ch03ProjectiveSpaceAxioms.lean"}
Cho $V$ là một không gian vectơ và $m \ge 1$. Một $m$-khung trải của $V$, hay một **khung trải gồm các không gian con** có số chiều $m$, là một tập các không gian con có số chiều $m$ của $V$. Mỗi vectơ khác không của $V$ phải thuộc đúng một không gian con trong số đó.
:::

Một $2$-khung trải của $\mathbb{F}_q^4$ là một tập các đường thẳng của $\mathbf{P}^3(\mathbb{F}_q)$ phủ mỗi điểm một lần. Mọi điểm của một không gian tạo thành một $1$-khung trải. Bản thân không gian vectơ $V$ là một khung trải của $V$ với một phần tử.

::: example ex:vebl-f4-spread (Ngày 1 từ trường có bốn phần tử)
Cho $\mathbb{F}_4 = \{0, 1, \omega, \omega + 1\}$ với $\omega^2 = \omega + 1$. Như một không gian vectơ trên $\mathbb{F}_2$, trường này có số chiều $2$, nên $\mathbb{F}_4^2$ có số chiều $4$ trên $\mathbb{F}_2$. Viết $0, 1, 2, 3$ cho bốn phần tử, theo thứ tự này. Khi đó tổng là tổng của các chữ số nhị phân không có số nhớ, và $2 \cdot 2 = 3$ và $2 \cdot 3 = 1$. Viết cặp $(a, b)$ thành số $4a + b$.

Các bội của một vectơ trên $\mathbb{F}_4$ là bốn vectơ, nên chúng là một không gian con có số chiều $2$ trên $\mathbb{F}_2$. Vectơ $(1, 2)$ có số $6$. Tích của vectơ này với $2$ và với $3$ là $(2, 3)$ và $(3, 1)$, với các số $11$ và $13$. Đây là hàng $6, 11, 13$ của ngày 1. Bốn hàng khác đến từ $(0, 1)$, $(1, 0)$, $(1, 1)$ và $(1, 3)$:
$$ \{1, 2, 3\}, \qquad \{4, 8, 12\}, \qquad \{5, 10, 15\}, \qquad \{7, 9, 14\} . $$
Hai đường thẳng khác nhau qua $0$ trong $\mathbb{F}_4^2$ chỉ có chung $0$, và mỗi vectơ nằm trên một đường thẳng như vậy. Vậy đây là một khung trải. @fig:vebl-spread cho thấy khung trải này.
:::

::: figure fig:vebl-spread {fig=g25-vebl-spread width=0.8}
Một khung trải của $\mathbf{P}^3(\mathbb{F}_2)$, ngày 1 của câu đố. Năm đường thẳng rời nhau phủ mười lăm điểm. Chúng là năm điểm của đường thẳng $\mathbf{P}^1(\mathbb{F}_4)$, khi xét trên $\mathbb{F}_2$. Hai trong năm đường thẳng được vẽ với các chỗ gấp khúc.
:::

::: theorem thm:vebl-spread (Khi nào khung trải tồn tại) {lean="none: this library has not stated it yet"}
Cho $q$ là một lũy thừa nguyên tố và $n, m \ge 1$. Không gian $\mathbb{F}_q^n$ có một $m$-khung trải khi và chỉ khi $m$ chia hết $n$. Mỗi $m$-khung trải của $\mathbb{F}_q^n$ có $(q^n - 1) / (q^m - 1)$ phần tử.
:::

::: proof
Giả sử có một $m$-khung trải với $N$ phần tử. Mỗi phần tử có $q^m - 1$ vectơ khác không, và tổng cộng các phần tử chứa mỗi vectơ khác không một lần. Vậy $N (q^m - 1) = q^n - 1$. Chia $n$ cho $m$ với số dư $r$, nên $n = am + r$ với $0 \le r < m$. Khi đó
$$ q^n - 1 = q^r (q^{am} - 1) + (q^r - 1) . $$ {#eq:vebl-remainder}
Theo công thức tổng của một cấp số nhân, số $q^m - 1$ là một ước của $q^{am} - 1$. Vậy nó là một ước của $q^r - 1$. Nhưng $0 \le q^r - 1 < q^m - 1$, nên $q^r - 1 = 0$ và $r = 0$.

Ngược lại, cho $n = am$. Theo @thm:ffld-existence, có một trường $L$ với $q^m$ phần tử, và theo @thm:ffld-subfields, trường này chứa một trường có $q$ phần tử, và ta lấy trường con này làm $\mathbb{F}_q$. Vậy $L$ là một không gian vectơ có số chiều $m$ trên $\mathbb{F}_q$. Không gian $L^a$ có số chiều $am = n$ trên $\mathbb{F}_q$, nên nó đẳng cấu với $\mathbb{F}_q^n$. Các không gian con có số chiều $1$ của $L^a$ trên $L$ có số chiều $m$ trên $\mathbb{F}_q$. Mỗi vectơ khác không của $L^a$ thuộc đúng một không gian con trong số đó. Vậy các không gian con này là một $m$-khung trải.
:::

Vậy $\mathbf{P}^3(\mathbb{F}_q)$ có một khung trải gồm $q^2 + 1$ đường thẳng, và $\mathbf{P}^4(\mathbb{F}_q)$ không có tập đường thẳng rời nhau nào phủ mọi điểm. Trong trường hợp thứ nhất, đây là một mô hình của đường thẳng trên $\mathbb{F}_{q^2}$ bên trong không gian trên $\mathbb{F}_q$.

::: example ex:vebl-kirkman (Bảy ngày)
Bảng của @sec:vebl-opening gồm bảy khung trải của $\mathbf{P}^3(\mathbb{F}_2)$. Bạn có thể kiểm tra điều này bằng tay. Trong mỗi hàng, số thứ ba là tổng của hai số kia không có số nhớ, nên hàng là một đường thẳng. Vào mỗi ngày, cả mười lăm số đều xuất hiện, nên ngày đó là một khung trải. Và không hàng nào xuất hiện hai lần, nên $7 \cdot 5 = 35$ hàng là mọi đường thẳng. Hai nữ sinh bất kỳ nằm trên đúng một đường thẳng. Vậy họ đi cùng nhau đúng một lần.

Một tập các khung trải dùng mỗi đường thẳng đúng một lần được gọi là một bộ đóng gói. Chương trình tìm mọi khung trải và mọi bộ đóng gói của $\mathbf{P}^3(\mathbb{F}_2)$ bằng cách tìm kiếm. Có $56$ khung trải và $240$ bộ đóng gói, và bảng của ta là một trong các bộ đóng gói đó.
:::

::: remark rem:vebl-other-solutions (Các lời giải khác)
Câu đố không đòi hỏi các hàng phải là các đường thẳng của $\mathbf{P}^3(\mathbb{F}_2)$. Một lời giải là một tập bất kỳ gồm $35$ bộ ba của mười lăm điểm, trong đó mỗi cặp nằm trong đúng một bộ ba, được chia thành bảy ngày. Một tập bộ ba như vậy thỏa V1 và V3, với ba điểm trên mỗi đường thẳng. Nếu tập đó cũng thỏa V2, thì nó là một không gian xạ ảnh tổng hợp với $15$ điểm. Số điểm này quá nhiều cho một đường thẳng có ba điểm, và quá nhiều cho một mặt phẳng, vì một mặt phẳng có ba điểm trên mỗi đường thẳng thì có bảy điểm (@thm:rpp-counts). Vậy số chiều của không gian đó ít nhất là $3$, và theo @cor:vebl-finite, không gian đó là $\mathbf{P}^3(\mathbb{F}_2)$. Có những lời giải trong đó V2 sai, và @exr:vebl-not-a-space cho một lời giải như vậy.
:::

Khung trải xuất hiện trở lại trong Chương 6. Ở đó, một khung trải của một không gian vectơ có số chiều $2m$ gồm các không gian con có số chiều $m$ cho một mặt phẳng afin. Các vectơ là các điểm, và các không gian con của khung trải cùng với các ảnh tịnh tiến của chúng là các đường thẳng. Các khung trải của @thm:vebl-spread cho các mặt phẳng trên các trường, và các khung trải khác cho các mặt phẳng trong đó định lý Desargues sai.

::: check chk:vebl-spreads
1. Một khung trải của $\mathbf{P}^3(\mathbb{F}_3)$ có bao nhiêu đường thẳng? Một $3$-khung trải của $\mathbb{F}_2^6$ có bao nhiêu mặt phẳng?
2. Có thể chia các điểm của $\mathbf{P}^4(\mathbb{F}_2)$ thành các đường thẳng rời nhau không? Cho một lý do chỉ dùng số điểm.
3. Trong một khung trải gồm các đường thẳng của $\mathbf{P}^3(\mathbb{F}_q)$, chứng minh rằng mỗi mặt phẳng chứa đúng một đường thẳng của khung trải.
:::
