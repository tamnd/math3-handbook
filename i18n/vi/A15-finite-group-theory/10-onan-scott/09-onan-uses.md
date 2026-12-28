---
title: "Ứng dụng của định lý"
source: content/A15-finite-group-theory/10-onan-scott/09-onan-uses.md
source_hash: "71189061"
translator: agent
reviewed_by: ""
---

Người ta dùng @thm:onan-scott như thế nào? Để chứng minh một điều cho mọi nhóm nguyên thủy, ta có thể chứng minh nó cho từng kiểu trong năm kiểu. Ví dụ đầu tiên của ta là danh sách các nhóm con tối đại của $A_n$ và $S_n$.

## Các nhóm con tối đại của nhóm đối xứng

::: corollary cor:onan-maximal-symmetric (Các nhóm con tối đại của $A_n$ và $S_n$) {lean="none: không có trong Mathlib"}
Cho $n \ge 5$, cho $A$ là $A_n$ hoặc $S_n$, và cho $G \ne A_n$ là một nhóm con tối đại của $A$. Khi đó $G = A \cap M$ với một trong các nhóm con $M$ sau đây của $S_n$, sai khác phép liên hợp trong $S_n$:

(a) $M = S_a \times S_b$ với $n = a + b$ và $1 \le a < b$, nhóm con ổn định của một tập gồm $a$ điểm;

(b) $M = S_a \wr S_b$ với $n = ab$ và $a, b \ge 2$, nhóm con ổn định của một phân hoạch thành $b$ tập, mỗi tập có $a$ điểm;

(c) $M = \mathrm{AGL}_d(p)$ với $n = p^d$;

(d) $M = W(T, k)$ với $n = |T|^{k-1}$, trong đó $T$ là một nhóm đơn không abel và $k \ge 2$;

(e) $M = S_m \wr S_l$ với tác động tích, trong đó $n = m^l$, $m \ge 5$ và $l \ge 2$;

(f) $M = G$ là một nhóm nguyên thủy kiểu hầu đơn.
:::

Hệ quả này không nói rằng mỗi nhóm trong các trường hợp từ (a) đến (f) đều tối đại. Chứng minh dùng ý tưởng đơn giản rằng một nhóm con tối đại bằng mỗi nhóm hợp lý chứa nó.

::: proof
Ta có $A_n \not\le G$. Với $A = A_n$, điều này là rõ, vì $G \ne A$. Với $A = S_n$, một nhóm con chứa $A_n$ là $A_n$ hoặc $S_n$.

*Nguyên tắc.* Cho $G \le M \le S_n$ và $A_n \not\le M$. Khi đó $A \cap M \ne A$, và $G \le A \cap M$. Vì $G$ tối đại, $G = A \cap M$.

*Một tiêu chuẩn cho $A_n \not\le M$.* Cho $R \ne 1$ là một nhóm con chuẩn tắc của $M$ khác $A_n$ và khác $S_n$. Khi đó $A_n \not\le M$. Thật vậy, nếu không thì $M$ sẽ là $A_n$ hoặc $S_n$, và $R$ sẽ là một trong các nhóm con chuẩn tắc của chúng (@thm:alt-an-simple, @cor:alt-normal-sn).

*$G$ không bắc cầu.* Khi đó $G$ giữ nguyên một tập gồm $a$ điểm với $1 \le a \le n/2$. Cho $M$ là nhóm con ổn định của tập này trong $S_n$. Nhóm bắc cầu $A_n$ không nằm trong $M$, nên $G = A \cap M$. Giả sử $a = n/2$. Nhóm con ổn định $M'$ của phân hoạch thành tập này và phần bù của nó chứa $M$ với chỉ số 2. Nhóm $A_n$ là nguyên thủy, nên $A_n \not\le M'$, và theo nguyên tắc trên, $G = A \cap M'$. Vì $n \ge 5$, ta có $a \ge 3$, và $M$ chứa các hoán vị lẻ. Vậy $A \cap M$ và $A \cap M'$ có cấp khác nhau, một mâu thuẫn. Do đó $a < n/2$, và đây là (a).

*$G$ bắc cầu và không nguyên thủy.* Khi đó $G$ giữ nguyên một phân hoạch như trong (b). Nhóm con ổn định $M$ của phân hoạch này là $S_a \wr S_b$ theo @thm:prim-imprimitive. Nó không chứa nhóm nguyên thủy $A_n$. Vậy $G = A \cap M$.

*$G$ nguyên thủy.* Ta dùng kiểu của $G$ và @thm:onan-scott.

Nếu $G$ thuộc kiểu afin, thì $G \le M = \mathrm{AGL}_d(p)$ theo @thm:prim-affine. Các phép tịnh tiến tạo thành một nhóm con chuẩn tắc abel của $M$. Theo tiêu chuẩn trên, $A_n \not\le M$, và $G = A \cap M$. Đây là (c).

Nếu $G$ thuộc kiểu hầu đơn, ta có (f).

Nếu $G$ thuộc kiểu đường chéo, thì $G \le M = W(T, k)$. Nhóm này có nhóm con chuẩn tắc $T^k$ với $k \ge 2$. Nhóm con đó khác $A_n$ và khác $S_n$: nó không đơn, và nó bằng nhóm con hoán tử của chính nó, còn $S_n$ thì không. Vậy $G = A \cap M$, và đây là (d).

Nếu $G$ thuộc kiểu tích, thì $G \le H \wr S_l \le M = \operatorname{Sym}(Y) \wr S_l$ với $m = |Y|$. Đế của $H$ không giải được, nên $m \ge 5$ (@thm:solv-sn). Nhóm $\operatorname{Alt}(Y)^l$ chuẩn tắc trong $M$, và ta áp dụng tiêu chuẩn như trước. Đây là (e).

Nếu $G$ thuộc kiểu tích vòng hoa xoắn, thì $N = \operatorname{Soc}(G) \cong T^k$ chính quy. Ta đồng nhất $X$ với $N$ sao cho $N$ tác động bằng các phép tịnh tiến trái. Cho $M$ là chuẩn hóa tử của $N$ trong $\operatorname{Sym}(X)$. Khi đó $G \le M$, và tiêu chuẩn với $R = N$ cho $G = A \cap M$. Theo @thm:prim-holomorph, $M$ chứa nhóm $C$ gồm các phép tịnh tiến phải. Nhóm này đẳng cấu với $N$, và nó giao hoán với mọi phần tử của $N$. Vì $C$ là một lũy thừa của một nhóm đơn không abel, nó bằng nhóm con hoán tử của chính nó, nên $C \le A_n \le A$. Do đó $C \le G$. Điều này mâu thuẫn với $C_G(N) = 1$ trong @prop:onan-embedding. Vậy kiểu này không xảy ra.
:::

Với $n = 5$, danh sách cho $S_5$ rất ngắn: $S_1 \times S_4$, $S_2 \times S_3$ và $\mathrm{AGL}_1(5)$, ngoài $A_5$. Với $n = 8$ và $A = A_8$, nhóm $A \cap (S_2 \wr S_4)$ của trường hợp (b) không tối đại. Nó nằm trong một nhóm $\mathrm{AGL}_3(2)$, và nhóm này nằm trong $A_8$ [@basile2001]. Bản thân nhóm $\mathrm{AGL}_3(2)$ tối đại trong $A_8$, xem @exr:onan-agl-maximal.

Khi nào các nhóm trong danh sách là tối đại? Với (a) và (b), câu trả lời ngắn gọn [@basile2001]. Các nhóm $A \cap (S_a \times S_b)$ với $a \ne b$ tối đại trong $A$. Các nhóm $A \cap (S_a \wr S_b)$ tối đại, trừ trường hợp $A = A_8$ với $a = 2$ và $b = 4$. Với các nhóm nguyên thủy từ (c) đến (f), Liebeck, Praeger và Saxl đã quyết định những nhóm nào trong số đó là tối đại [@liebeck1987]. Kết quả ấy, *định lý của Liebeck, Praeger và Saxl*, liệt kê các ngoại lệ, và nó dùng sự phân loại các nhóm đơn hữu hạn. Ta không chứng minh nó ở đây.

## Năm kiểu hay tám kiểu

Các sách khác chia các nhóm nguyên thủy thành tám kiểu. Cách chia mịn hơn này do Kovács gợi ý và được Praeger dùng lần đầu [@praeger1990; @praegerschneider2015]. Nó tách các nhóm có hai nhóm con chuẩn tắc tối tiểu khỏi các nhóm khác, và nó chia kiểu tích theo nhóm $H$ của @lem:onan-coordinates. Bảng sau so sánh các tên.

| Kiểu của ta | Kiểu mịn hơn | Điều kiện |
| --- | --- | --- |
| kiểu afin | HA | không có |
| kiểu hầu đơn | AS | không có |
| kiểu đường chéo | HS | $k = 2$ và nhóm đỉnh là $1$ |
| kiểu đường chéo | SD | có đúng một nhóm con chuẩn tắc tối tiểu |
| kiểu tích | PA | $H$ thuộc kiểu hầu đơn |
| kiểu tích | HC | $H$ thuộc kiểu HS |
| kiểu tích | CD | $H$ thuộc kiểu SD |
| kiểu tích vòng hoa xoắn | TW | không có |

Từ trên xuống dưới, các chữ cái viết tắt các tên tiếng Anh: holomorph of an abelian group (nhóm toàn hình của một nhóm abel), almost simple (hầu đơn), holomorph of a simple group (nhóm toàn hình của một nhóm đơn) và simple diagonal (đường chéo đơn). Tiếp theo là product action (tác động tích), holomorph of a compound group (nhóm toàn hình của một nhóm phức hợp), compound diagonal (đường chéo phức hợp) và twisted wreath (vòng hoa xoắn). Một nhóm nguyên thủy có hai nhóm con chuẩn tắc tối tiểu khi và chỉ khi nó thuộc kiểu HS hoặc kiểu HC. Trong hai kiểu này và trong kiểu HA, nhóm chứa một nhóm con chuẩn tắc chính quy $M$ với $\lambda(M)\rho(M) \le G \le \operatorname{Hol}(M)$.

## Nhóm tựa nguyên thủy

Một **nhóm tựa nguyên thủy** là một nhóm bắc cầu trong đó mỗi nhóm con chuẩn tắc khác $1$ đều bắc cầu. Mọi nhóm nguyên thủy đều tựa nguyên thủy theo @thm:prim-normal-transitive. Điều ngược lại sai: @pit:prim-quasiprimitive cho thấy $A_5$ trên 12 đỉnh của một khối hai mươi mặt đều. Cũng như vậy, mỗi tác động bắc cầu của một nhóm đơn là tựa nguyên thủy.

Vì sao lại xét điều kiện yếu hơn này? Cho $G$ tác động bắc cầu lên các đỉnh của một đồ thị. Các quỹ đạo của một nhóm con chuẩn tắc tạo thành một đồ thị nhỏ hơn, và $G$ lại tác động lên đồ thị này. Nếu $G$ là tựa nguyên thủy, thì không nhóm con chuẩn tắc nào khác $1$ cho một đồ thị nhỏ hơn có nhiều hơn một đỉnh. Praeger đã chứng minh một định lý thuộc loại O'Nan-Scott cho các nhóm này [@praeger1993]. Ta phát biểu nó theo dạng của [@fawcett2021] và không chứng minh nó ở đây. Một nhóm tựa nguyên thủy hữu hạn có nhiều nhất hai nhóm con chuẩn tắc tối tiểu, nên đế của nó vẫn là $T^k$. Các kiểu vẫn như cũ, với các điều kiện yếu hơn:

- trong kiểu hầu đơn, $T$ có thể chính quy;
- trong kiểu đường chéo, nhóm đỉnh chỉ cần bắc cầu trên $k$ nhân tử, hoặc $k = 2$ và nó là $1$;
- trong kiểu tích, $H$ chỉ cần tựa nguyên thủy, và với $H$ hầu đơn, tác động không nhất thiết là tác động tích;
- trong kiểu tích vòng hoa xoắn, đế chính quy, và $G_x$ chỉ cần bắc cầu trên $k \ge 2$ nhân tử.

## Tìm kiểu bằng một chương trình

Chứng minh của định lý cũng là một phương pháp. Với một nhóm nhỏ được cho bằng các hoán vị, mỗi bước đều có thể tính được.

::: algorithm alg:onan-type (Kiểu của một nhóm nguyên thủy) {lean="none: được kiểm tra bằng các phép kiểm thử Go"}
Đầu vào: một nhóm nguyên thủy $G$ trên $\{0, \dots, n - 1\}$, dưới dạng danh sách các phần tử của nó. Đầu ra: kiểu và số $k$.

1. Tính $N = \operatorname{Soc}(G)$. Nếu $N$ abel, trả về *kiểu afin* và số $d$ với $|N| = p^d$.
2. Tính các nhân tử đơn $T_1, \dots, T_k$ của $N$. Nếu $k = 1$, trả về *kiểu hầu đơn*.
3. Tính nhóm con ổn định $N_0$ của điểm $0$. Nếu $|N_0| = 1$, trả về *kiểu tích vòng hoa xoắn*.
4. Tính cấp $q$ của ảnh của phép chiếu của $N_0$ lên $T_1$. Nếu $q = |T_1| = |N_0|$, trả về *kiểu đường chéo*.
5. Nếu không, trả về *kiểu tích*.
:::

*Thuật toán đúng.* Các bước từ 1 đến 3 đọc ra các kiểu 1, 2 và 5 từ bảng của @thm:onan-scott. Trong kiểu 3, phép chiếu của $N_0 \cong T$ lên $T_1$ là song ánh, nên bước 4 tìm được $q = |T_1| = |N_0|$. Trong kiểu 4, nhóm $N_0$ là một tích trực tiếp của $l \ge 2$ nhóm không tầm thường. Nếu $q = |T_1|$, thì ta ở Trường hợp C2 của chứng minh, và $|N_0| = |T|^l > q$. Vậy bước 4 không trả về kiểu sai. Phép chiếu của $N_0$ lên $T_1$ có hạt nhân $N_0 \cap C(T_1)$, và điều này cho $q$.

```go file=examples/A15/onan/type.go region=type
// Find returns the type of the primitive group g and the number k of simple
// factors of its socle (alg:onan-type). It does not test that g is primitive.
func Find(g *fitting.Group) (t Type, k int) {
    n := g.Socle()
    if n.In(g.Centralizer(n)) {
        return Affine, len(factors(n.Len()))
    }
    ts := g.Components() // the simple factors T_1, ..., T_k of the socle
    m := Fixer(g, n, 0)  // the stabilizer of a point in the socle
    // The elements of m with trivial first coordinate commute with T_1.
    kernel := fitting.Meet(m, g.Centralizer(ts[0]))
    switch image := m.Len() / kernel.Len(); {
    case len(ts) == 1:
        return AlmostSimple, 1
    case m.Len() == 1:
        return Twisted, len(ts)
    case image == ts[0].Len() && m.Len() == image:
        return Diagonal, len(ts)
    default:
        return Product, len(ts)
    }
}
```

Các nhân tử đơn của $N$ là các thành phần của $G$ theo nghĩa của Chương 7. Điều này đúng vì $C_G(N) = 1$, nên $G$ không có nhóm con chuẩn tắc giải được nào khác $1$. Các phép kiểm thử chạy chương trình trên mọi nhóm của @ex:onan-small, trên năm nhóm của @ex:onan-a5-sixty, và trên các nhóm có đế $A_5 \times A_5$ với bậc 25 và 36.

Với các bậc lớn, không ai liệt kê các phần tử. Các chương trình tốt trước hết tìm các phần tử sinh của đế, bằng các phương pháp của @thm:prim-minimal-block và từ các phần tử ngẫu nhiên. Sau đó kiểu được suy ra từ cấp của các nhóm con như ở trên.

::: check chk:onan-uses
1. Những nhóm nào từ (a) đến (f) tồn tại với $n = 7$ và $A = S_7$? Hãy bỏ qua (f).
2. Nhóm $A_5 \times A_5$ trên 60 điểm thuộc kiểu nào trong tám kiểu mịn hơn?
3. Cho $C = \langle (1\ 2) \rangle$. $S_5$ có tựa nguyên thủy trên 60 lớp kề của $C$ không? Nó có nguyên thủy không?
:::
