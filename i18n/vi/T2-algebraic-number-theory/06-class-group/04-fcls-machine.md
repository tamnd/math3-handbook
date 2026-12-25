---
title: "Tính nhóm lớp bằng máy"
source: content/T2-algebraic-number-theory/06-class-group/04-fcls-machine.md
source_hash: "64c5f0a6"
translator: agent
reviewed_by: ""
---


Bảy phép tính có cùng một khuôn mẫu: liệt kê các iđêan nguyên tố, tìm các quan hệ, rút gọn nhóm. Việc rút gọn là đại số tuyến tính trên $\mathbb{Z}$, và một chương trình làm được việc đó. Câu hỏi của mục này là một chương trình như vậy chứng minh được điều gì.

## Ma trận quan hệ

Cho $\mathfrak{p}_1, \dots, \mathfrak{p}_k$ là các iđêan nguyên tố mà các lớp của chúng sinh ra $\operatorname{Cl}(K)$, chẳng hạn các iđêan nguyên tố có chuẩn nhiều nhất là $M_K$. Ánh xạ
$$ \mathbb{Z}^k \to \operatorname{Cl}(K), \qquad (e_1, \dots, e_k) \mapsto [\mathfrak{p}_1^{e_1}\cdots\mathfrak{p}_k^{e_k}] $$
là một đồng cấu toàn ánh. Gọi $\Lambda$ là hạt nhân của nó. Các phần tử của $\Lambda$ là các quan hệ của @prop:fcls-generators, và $\mathbb{Z}^k/\Lambda \cong \operatorname{Cl}(K)$.

::: definition def:fcls-relation-matrix (Ma trận quan hệ)
Một **ma trận quan hệ của nhóm lớp** $\operatorname{Cl}(K)$ là một ma trận nguyên có $k$ cột mà các hàng của nó sinh ra nhóm $\Lambda$ của mọi quan hệ giữa các phần tử sinh $[\mathfrak{p}_1], \dots, [\mathfrak{p}_k]$.
:::

::: lean def:fcls-relation-matrix
:::

Tập A3 tính thương của $\mathbb{Z}^k$ theo các hàng của một ma trận. Nếu $D$ là dạng chuẩn Smith của ma trận đó với các phần tử trên đường chéo $d_1 \mid d_2 \mid \dots \mid d_k$, thì thương là $\mathbb{Z}/d_1 \times \dots \times \mathbb{Z}/d_k$ (@thm:fab-smith, @alg:fab-structure). Với $\mathbb{Q}(\sqrt{-30})$ và các iđêan nguyên tố $\mathfrak{p}_2$, $\mathfrak{p}_3$, $\mathfrak{p}_5$, các quan hệ của @ex:fcls-minus-30 cho
$$ A = \begin{pmatrix} 2 & 0 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 2 \\ 1 & 1 & 1 \end{pmatrix}, \qquad D = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 2 \\ 0 & 0 & 0 \end{pmatrix}, $$
và nhóm là $\mathbb{Z}/2 \times \mathbb{Z}/2$, như trong @fig:fcls-relations.

::: figure fig:fcls-relations {fig=t2-fcls-relations width=0.9}
Từ các phần tử tới nhóm với $\mathbb{Q}(\sqrt{-30})$. Mỗi phần tử ở bên trái cho một hàng các số mũ của $\mathfrak{p}_2$, $\mathfrak{p}_3$, $\mathfrak{p}_5$. Dạng chuẩn Smith của ma trận có đường chéo $1, 2, 2$, và phần tử $1$ cho một nhân tử tầm thường.
:::

## Một phép tìm chứng minh được điều gì

Một chương trình tìm các quan hệ theo cùng cách như ta làm. Nó duyệt qua các phần tử $\alpha$ có tọa độ nhỏ, và giữ lại những phần tử mà $(\alpha)$ là một tích của các $\mathfrak{p}_i$. Nhưng các quan hệ tìm được theo cách này sinh ra một nhóm con $\Lambda'$ của $\Lambda$, và không có gì trong phép tìm cho ta biết rằng $\Lambda' = \Lambda$.

::: proposition prop:fcls-search (Các quan hệ từ một phép tìm) {lean="none: mệnh đề làm việc với dàn các quan hệ của nhóm lớp, mà Mathlib không có"}
Cho $\Lambda' \subseteq \Lambda$ là một nhóm con được sinh bởi các quan hệ mà ta biết, và cho $G = \mathbb{Z}^k/\Lambda'$.

1. Nhóm $\operatorname{Cl}(K)$ là một nhóm thương của $G$. Nếu $G$ hữu hạn, thì $h_K$ chia hết $\lvert G \rvert$.
2. Cho $G$ hữu hạn. Khi đó $G \cong \operatorname{Cl}(K)$ theo ánh xạ trên khi và chỉ khi với mọi phần tử có cấp nguyên tố trong $G$, cho bởi $e \in \mathbb{Z}^k$, iđêan $\mathfrak{p}_1^{e_1}\cdots\mathfrak{p}_k^{e_k}$ không phải là iđêan chính.
:::

::: proof
Ánh xạ $G \to \operatorname{Cl}(K)$ được xác định đúng đắn, vì $\Lambda' \subseteq \Lambda$, và nó là toàn ánh. Đó là phần thứ nhất. Với phần thứ hai, gọi $N$ là hạt nhân của ánh xạ này. Nếu $N$ không tầm thường, nó là một nhóm hữu hạn có một phần tử có cấp nguyên tố (@thm:act-cauchy), và phần tử này cho một iđêan chính. Nếu $N$ tầm thường, không phần tử nào của $G$ ngoài $0$ cho một iđêan chính.
:::

Vậy phép tìm cho nửa trên của công việc, và phần thứ hai cho ta biết chính xác điều gì còn lại cho nửa dưới. Với $\mathbb{Q}(\sqrt{-14})$, các quan hệ đã biết cho một nhóm cyclic cấp $4$, và phần tử duy nhất có cấp nguyên tố của nó là $2c$ theo ký hiệu cộng. Đây là lý do mà việc kiểm tra một iđêan là đủ trong @ex:fcls-minus-14. Với $\mathbb{Z}/2 \times \mathbb{Z}/2$ có ba phần tử cấp $2$, và ta đã kiểm tra ba iđêan.

::: algorithm alg:fcls-class-group (Một nhóm có toàn ánh lên nhóm lớp) {lean="none: thuật toán dựa trên các phần tử sinh và dàn các quan hệ của nhóm lớp, mà Mathlib không có"}
Đầu vào: vành $\mathcal{O}_K$, cho dưới dạng $\mathbb{Z}[x]/(F)$, một cận sao cho các iđêan nguyên tố có chuẩn nhiều nhất là cận này sinh ra $\operatorname{Cl}(K)$, và một cỡ tìm kiếm $s$. Đầu ra: các iđêan nguyên tố, các quan hệ từ các phần tử có tọa độ trong $\{-s, \dots, s\}$, cùng hạng và các nhân tử bất biến của nhóm thương $G$.

```go file=examples/T2/classgroup/classgroup.go region=group
// Group returns the primes of norm at most bound, the relations that the
// elements with coordinates at most size give, and the invariant factors
// d_1 | d_2 | ... of Z^k modulo the relations. free is the rank of the free
// part, and it is 0 when enough relations were found. The class group is a
// quotient of this group, so the product of the factors is an upper bound
// for the class number.
func Group(r ideals.Ring, bound float64, size int64) (ps []ideals.Ideal, rel [][]int64, free int, factors []int64) {
    ps = Primes(r, bound)
    if len(ps) == 0 {
        return ps, nil, 0, nil // no generators: the group is trivial
    }
    elements(r.N(), size, func(x ideals.Elem) {
        if e, ok := Factor(r, r.New(x), ps); ok && !slices.ContainsFunc(rel, func(f []int64) bool { return slices.Equal(e, f) }) {
            rel = append(rel, e)
        }
    })
    if len(rel) == 0 {
        return ps, rel, len(ps), nil
    }
    free, big := smith.Structure(smith.FromInts(rel))
    for _, d := range big {
        factors = append(factors, d.Int64())
    }
    return ps, rel, free, factors
}
```
:::

Các hàm `Primes` và `Factor` tìm các iđêan nguyên tố trong số các iđêan có chuẩn nhỏ và chia cho chúng bằng số học iđêan của Chương 3. Với trường $\mathbb{Q}(\sqrt[3]{7})$ và các tọa độ đến $2$, chương trình tìm được $29$ quan hệ giữa $5$ iđêan nguyên tố và nhóm $\mathbb{Z}/3$. Ta đã tìm được cùng nhóm đó với $3$ phần tử.

Câu trả lời của @alg:fcls-class-group là một cận trên: nếu hạng là $0$, thì $h_K$ chia hết tích của các nhân tử. Nếu cận là $M_K$, hạng là $0$ và tích là $1$, thì $h_K = 1$ được chứng minh. Trong mọi trường hợp khác, một chứng minh cần phần thứ hai của @prop:fcls-search, nên ta cần một phép kiểm tra iđêan chính.

## Iđêan này có phải là iđêan chính không?

Có hai cách chứng minh rằng một iđêan $\mathfrak{a}$ có chuẩn $n$ không phải là iđêan chính. Cách thứ nhất là một đồng dư loại trừ các chuẩn $\pm n$, như với $\mathbb{Q}(\sqrt{10})$ và $\mathbb{Q}(\sqrt[3]{7})$. Cách này ngắn, nhưng không nhất thiết có một đồng dư như vậy. Cách thứ hai là kiểm tra mọi phần tử có kích thước bị chặn, và cách này luôn làm được. Với một trường bậc hai ảo, chuẩn là một dạng dương, nên chỉ có hữu hạn phần tử có chuẩn $n$. Một trường bậc hai thực có một phần tử khả nghịch lớn hơn $1$, vì phương trình Pell có nghiệm (@thm:pell-existence), và một phần tử khả nghịch như vậy giúp ta.

::: lemma lem:fcls-real-generator (Một phần tử sinh có kích thước bị chặn) {lean="none: Mathlib không có cận cho một phần tử sinh của một iđêan chính trong một trường bậc hai thực qua phần tử khả nghịch cơ bản"}
Cho $K \subset \mathbb{R}$ là một trường bậc hai thực, cho $\varepsilon > 1$ là một phần tử khả nghịch của $\mathcal{O}_K$, và cho $\mathfrak{a}$ là một iđêan chính có chuẩn $n$. Khi đó $\mathfrak{a}$ có một phần tử sinh $\gamma$ với $\lvert \gamma \rvert < \sqrt{n\varepsilon}$ và $\lvert \gamma' \rvert \leq \sqrt{n\varepsilon}$, trong đó $\gamma'$ là liên hợp của nó. Nói riêng $\lvert \gamma - \gamma' \rvert < 2\sqrt{n\varepsilon}$.
:::

::: proof
Cho $\gamma_0$ là một phần tử sinh. Các số $\varepsilon^j\gamma_0$ với $j \in \mathbb{Z}$ cũng là phần tử sinh. Các khoảng $[\varepsilon^j\sqrt{n/\varepsilon}, \varepsilon^{j+1}\sqrt{n/\varepsilon})$ phủ các số dương, nên một $\gamma = \varepsilon^j\gamma_0$ nào đó có $\sqrt{n/\varepsilon} \leq \lvert \gamma \rvert < \sqrt{n\varepsilon}$. Từ $\lvert \gamma\gamma' \rvert = n$ ta được $\lvert \gamma' \rvert = n/\lvert \gamma \rvert \leq \sqrt{n\varepsilon}$. Khẳng định cuối là bất đẳng thức tam giác.
:::

Với $\gamma = x + y\sqrt d$, điều này cho $\lvert y \rvert\sqrt d < \sqrt{n\varepsilon}$, nên chỉ còn hữu hạn $y$, và với mỗi giá trị đó, $x^2 = dy^2 \pm n$ có nhiều nhất bốn nghiệm. Trong $\mathbb{Q}(\sqrt{82})$, không đồng dư nào chứng minh được điều ta muốn, và @exr:fcls-sqrt-82 dùng bổ đề này. Bổ đề cần một phần tử khả nghịch bất kỳ lớn hơn $1$, và T1 tìm được một phần tử như vậy bằng liên phân số của $\sqrt d$. Với các trường có bậc cao hơn, định lý về các phần tử khả nghịch của Chương 7 đóng vai trò của $\varepsilon$.

Vậy với một trường bậc hai, một chương trình có thể quyết định hai iđêan có nằm trong cùng một lớp không: $[\mathfrak{a}] = [\mathfrak{b}]$ khi và chỉ khi $\mathfrak{a}\mathfrak{b}'$ là iđêan chính, trong đó $\mathfrak{b}'$ là iđêan liên hợp, vì $\mathfrak{b}\mathfrak{b}' = (\operatorname{N}\mathfrak{b})$ (@lem:idfn-conjugate). Hàm `Classes` trong gói của chúng tôi duyệt qua mọi iđêan có chuẩn nhiều nhất là $M_K$ và giữ lại một iđêan của mỗi lớp. Theo @thm:fcls-finite, không lớp nào bị bỏ sót, nên độ dài danh sách của nó là $h_K$. Nếu nhóm $G$ của @alg:fcls-class-group có cấp này, thì $G \cong \operatorname{Cl}(K)$ theo @prop:fcls-search. Điều này chứng minh câu trả lời. Nếu $G$ vô hạn hoặc lớn hơn, cỡ tìm kiếm quá nhỏ, và ta nhân đôi nó. Quá trình này phải kết thúc. Nhóm $\Lambda$ là hữu hạn sinh, và mỗi quan hệ là hiệu của hai quan hệ từ các phần tử của $\mathcal{O}_K$, vì $\alpha = (\alpha\beta)/\beta$ với một $\beta$ thích hợp mà iđêan của nó là một tích của các iđêan nguyên tố của ta.

Với $243$ trường bậc hai có $\lvert d \rvert \leq 200$, cỡ $2$ là đủ trong $40$ trường hợp, cỡ $4$ trong $110$, cỡ $8$ trong $202$ và cỡ $16$ trong $242$. Trường cuối cùng cần cỡ $32$. Các dạng rút gọn của Chương 8, vốn không biết gì về iđêan, cho cùng các số lớp đó.

## Các biệt thức lớn hơn

@fig:fcls-growth cho thấy các số lớp của $305$ trường bậc hai ảo với $-1000 < d_K < 0$. Giá trị lớn nhất là $h_K = 36$ tại $d_K = -959$. Các giá trị tiếp theo là $33$ tại $-839$, $32$ tại $-791$ và $31$ tại $-719$ và $-911$. Nhưng $d_K = -163$ có $h_K = 1$. Chương 8 vẽ lại các trường đó và đếm các lớp của chúng bằng các dạng toàn phương. Ở đây ta đánh dấu các trường có số lớp chia hết cho $3$, những trường mà @thm:fcls-cubes trong mục tiếp theo không nói gì.

::: figure fig:fcls-growth {fig=t2-fcls-growth width=0.9}
Các số lớp của các trường bậc hai ảo với $-1000 < d_K < 0$ theo $\sqrt{\lvert d_K \rvert}$. Các chấm đậm là $84$ trường có $3 \mid h_K$. Đường thẳng là $h = \sqrt{\lvert d_K\rvert}$. Chấm cuối cùng ở độ cao $1$ là $d_K = -163$.
:::

Phương pháp của ta chậm với các biệt thức lớn, vì số các iđêan nguyên tố dưới $M_K$ tăng như $\sqrt{\lvert d_K\rvert}$, sai khác một lôgarit. Nếu giả thuyết Riemann tổng quát là đúng, thì các iđêan nguyên tố có chuẩn nhiều nhất là $12(\log\lvert d_K\rvert)^2$ sinh ra $\operatorname{Cl}(K)$ [@bach1990]. Các chương trình cho các trường lớn dùng một cận nhỏ hơn như vậy và các quan hệ ngẫu nhiên, và chúng tính các phần tử khả nghịch cùng một lúc [@cohen1993, Section 6.5]. Câu trả lời của chúng phụ thuộc vào giả thuyết cho đến khi một phép kiểm tra riêng gỡ bỏ sự phụ thuộc này.

::: check chk:fcls-machine
1. Cho hai phần tử sinh có các quan hệ $(2, 1)$ và $(0, 3)$, và không biết quan hệ nào khác. Tính $G$. Phải kiểm tra những iđêan nào để chứng minh $G \cong \operatorname{Cl}(K)$?
2. Một phép tìm trả về các nhân tử $2, 6$. Những số lớp nào có thể xảy ra?
3. Vì sao một phép tìm cho $G$ tầm thường không cần nửa thứ hai?
:::
