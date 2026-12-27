---
title: "Tìm các khối"
source: content/A15-finite-group-theory/01-permutation-groups/04-prim-algorithm.md
source_hash: "78ce6482"
translator: agent
reviewed_by: ""
---

Máy tính nhận một nhóm bắc cầu qua một vài phần tử sinh, chẳng hạn hai cách tráo hoàn hảo mười hai lá bài. Nó phải quyết định nhóm ấy có nguyên thủy không. Với một nhóm lớn, ta không thể lập danh sách mọi nhóm con chứa một nhóm con ổn định. Nhưng một cách chia các điểm thì dễ kiểm tra, vì chỉ cần xét các phần tử sinh. Ý tưởng của thuật toán là bắt đầu với hai điểm phải nằm cùng nhau rồi thu thập các hệ quả.

## Hai điểm trong một khối

Cho $x$ và $y$ là hai điểm khác nhau. Giao của hai khối chứa $x$ là một khối. (Theo @thm:prim-blocks, nó tương ứng với giao của hai nhóm con.) Vậy có một khối nhỏ nhất chứa $x$ và $y$, là giao của mọi khối chứa cả hai điểm.

Nếu $u$ và $v$ nằm trong một khối, thì $gu$ và $gv$ cũng nằm trong một khối, với mọi $g \in G$. Đây là quy tắc duy nhất mà ta cần. Hãy bắt đầu với cặp $\{x, y\}$, áp dụng các phần tử sinh vào mọi cặp đã biết, và gộp lớp của hai điểm mỗi khi hai lớp đó khác nhau.

::: algorithm alg:prim-minimal-block (Khối nhỏ nhất chứa hai điểm) {lean="none: được kiểm tra bằng các phép kiểm thử Go"}
Đầu vào: các phần tử sinh $s_1, \dots, s_k$ của một nhóm bắc cầu $G$ trên tập điểm $X$, và hai điểm $x \ne y$. Đầu ra: hệ khối chứa khối nhỏ nhất có $x$ và $y$.

1. Đặt mỗi điểm vào một lớp riêng. Gộp lớp của $x$ và lớp của $y$, rồi đặt cặp $(x, y)$ vào một hàng đợi rỗng.
2. Nếu hàng đợi rỗng, dừng lại. Các lớp là câu trả lời. Nếu không, lấy cặp đầu tiên $(u, v)$ ra khỏi hàng đợi.
3. Với mỗi phần tử sinh $s_i$, tìm các lớp của $s_iu$ và $s_iv$. Nếu chúng khác nhau, gộp chúng và đặt cặp $(s_iu, s_iv)$ vào cuối hàng đợi.
4. Quay lại bước 2.
:::

::: theorem thm:prim-minimal-block (Thuật toán cho kết quả đúng) {lean="none: được kiểm tra bằng các phép kiểm thử Go"}
@alg:prim-minimal-block dừng lại với hệ khối của khối nhỏ nhất chứa $x$ và $y$. Nếu $|X| = n$ và có $k$ phần tử sinh, thì có nhiều nhất $n - 1$ cặp vào hàng đợi, và thuật toán so sánh hai lớp nhiều nhất $k(n - 1)$ lần.
:::

::: proof
Một cặp chỉ vào hàng đợi khi hai lớp được gộp. Lúc đầu có $n$ lớp, nên điều này xảy ra nhiều nhất $n - 1$ lần. Mỗi cặp rời hàng đợi một lần và dẫn tới $k$ phép so sánh. Vậy thuật toán dừng lại trong phạm vi cận đã nêu.

Viết $u \sim v$ nếu lúc kết thúc $u$ và $v$ nằm trong cùng một lớp. Ta chứng minh rằng mỗi phần tử sinh $s$ giữ nguyên quan hệ này. Cho $u \sim v$. Các lớp lớn lên nhờ gộp hai điểm của các cặp trong hàng đợi. Vậy có một dãy $u = w_0, w_1, \dots, w_m = v$ trong đó mỗi $(w_{j-1}, w_j)$ hoặc $(w_j, w_{j-1})$ là một cặp đã có lần nằm trong hàng đợi. Khi cặp này rời hàng đợi, bước 3 bảo đảm rằng $sw_{j-1}$ và $sw_j$ nằm trong một lớp, và các lớp không bao giờ tách ra. Vậy $su \sim sv$. Do đó $s$ gửi mỗi lớp vào trong một lớp. Một tích các phần tử sinh cũng làm như vậy. Vì $G$ hữu hạn, $s^{-1}$ là một lũy thừa của $s$, và nó cũng gửi mỗi lớp vào trong một lớp. Vậy $G$ hoán vị các lớp, và các lớp tạo thành một hệ khối. Lớp của $x$ là một khối chứa $x$ và $y$.

Còn phải so sánh với khối nhỏ nhất $B$ chứa $x$ và $y$. Lớp của $x$ chứa $B$, vì nó là một khối có cả hai điểm. Theo chiều kia, hãy xét hệ khối của $B$. Hai điểm của cặp đầu tiên nằm trong một khối của hệ này. Nếu hai điểm $u$ và $v$ nằm trong một khối của hệ, thì $s_iu$ và $s_iv$ cũng vậy. Vậy mỗi cặp trong hàng đợi nằm trong một khối của hệ này, và mỗi lớp nằm trong một khối. Do đó lớp của $x$ nằm trong $B$, và hai tập bằng nhau.
:::

::: example ex:prim-shuffle-blocks (Trở lại hai cách tráo hoàn hảo)
Lấy hai cách tráo hoàn hảo $o$ và $i$ của @eq:prim-perfect-shuffles và hai điểm 0 và 11. Hàng đợi bắt đầu với $(0, 11)$. Cách tráo $o$ giữ cố định cả hai điểm, nên không có gì xảy ra. Cách tráo $i$ gửi chúng tới 1 và 10, và hai lớp này được gộp. Từ $(1, 10)$ ta được $(2, 9)$ nhờ $o$ và $(3, 8)$ nhờ $i$. Từ $(2, 9)$ ta được $(4, 7)$ và $(5, 6)$. Mọi phép so sánh khác đều gặp hai điểm của cùng một lớp. Lần chạy này có 6 cặp và 12 phép so sánh, và nó kết thúc với sáu khối $\{t, 11 - t\}$. @fig:prim-minimal-block vẽ lần chạy này.

Bây giờ hãy bắt đầu với 0 và 1. Khi đó lần lượt xuất hiện các cặp $(0, 2)$, $(1, 3)$, $(0, 4)$, và cứ thế tiếp tục; sau 11 lần gộp thì mọi điểm nằm trong một lớp. Chương trình thấy điều tương tự với 0 và mỗi $y$ từ 1 đến 10. Vậy theo nhận xét dưới đây, các khối $\{t, 11 - t\}$ là các khối không tầm thường duy nhất của nhóm này.
:::

::: figure fig:prim-minimal-block {fig=a15-prim-minimal-block width=0.95}
@alg:prim-minimal-block cho hai cách tráo hoàn hảo trên mười hai điểm, với cặp đầu tiên là 0 và 11. Mỗi hàng vẽ các lớp sau một hoặc hai lần gộp. Mỗi cung nối hai điểm của một cặp đã vào hàng đợi tính đến lúc đó, và các cặp mới được vẽ đậm.
:::

::: remark rem:prim-all-blocks (Mọi khối và phép kiểm tra tính nguyên thủy)
Một khối $B \ne \{x\}$ chứa $x$ cũng chứa khối nhỏ nhất của $x$ và $y$, với mỗi điểm $y \in B$ khác $x$. Vậy một nhóm bắc cầu là nguyên thủy khi và chỉ khi thuật toán trả về cả tập $X$ với một $x$ cố định và mọi $y \ne x$. Việc này cần $n - 1$ lần chạy. Nếu bạn biết các phần tử sinh của $G_x$, thì chỉ cần lấy một $y$ từ mỗi quỹ đạo của $G_x$. Một phần tử của $G_x$ gửi $y$ tới $y'$ sẽ chuyển khối nhỏ nhất của $x$ và $y$ thành khối nhỏ nhất của $x$ và $y'$. Thư viện của chương có phép kiểm tra này dưới dạng hàm `Primitive`.
:::

Dưới đây là vòng lặp của thuật toán viết bằng Go. Hàm `find` trả về tên của lớp chứa một điểm. Mỗi lớp là một cây gồm các điểm, và gốc của cây là tên của lớp.

```go file=examples/A15/permgroup/blocks.go region=minimalblock
queue := [][2]int{{x, y}}
class[find(y)] = find(x)
for len(queue) > 0 {
    u, v := queue[0][0], queue[0][1]
    queue = queue[1:]
    for _, s := range gens {
        if a, b := find(s[u]), find(s[v]); a != b {
            class[b] = a // join the classes of s(u) and s(v)
            queue = append(queue, [2]int{s[u], s[v]})
        }
    }
}
```

Phép kiểm thử `TestRandomImprimitive` dựng các nhóm ngẫu nhiên có các khối ẩn, và kiểm tra rằng thuật toán tìm được các khối nằm trong những khối ẩn đó.

## Các nhóm không nguyên thủy được dựng từ các nhóm nhỏ hơn

Giả sử một nhóm có một hệ khối không tầm thường. Khi đó ta có thể mô tả nó bằng hai nhóm nhỏ hơn: nhóm tác động bên trong một khối, và nhóm hoán vị các khối. Tích vòng hoa của A3 (@def:sdp-wreath) ghép hai nhóm đó lại. Nhắc lại rằng $K \wr P$ với $P \le S_k$ có các phần tử $((g_1, \dots, g_k), \sigma)$ với $g_j \in K$ và $\sigma \in P$. Nếu $K$ tác động lên một tập $B$, thì $K \wr P$ tác động lên $k$ bản sao của $B$, tức là lên các cặp $(i, b)$ với $1 \le i \le k$ và $b \in B$. Trước hết $\sigma$ chuyển chỗ các bản sao, sau đó $g_j$ tác động lên bản sao thứ $j$:

$$
((g_1, \dots, g_k), \sigma) \, (i, b) = (\sigma(i), \, g_{\sigma(i)} b) .
$$ {#eq:prim-wreath-action}

::: theorem thm:prim-imprimitive (Nhóm không nguyên thủy và tích vòng hoa) {lean="none: không có trong Mathlib ở dạng này"}
Cho $G \le \operatorname{Sym}(X)$ bắc cầu, với một hệ khối $B_1, \dots, B_k$. Đặt $B = B_1$, gọi $K \le \operatorname{Sym}(B)$ là nhóm các hoán vị mà $G_{\{B\}}$ cảm sinh trên $B$, và gọi $P \le S_k$ là nhóm mà $G$ cảm sinh trên các khối. Khi đó có một song ánh từ $\{1, \dots, k\} \times B$ tới $X$ biến $G$ thành một nhóm con của $K \wr P$ với tác động @eq:prim-wreath-action. Nói riêng, $|G|$ chia hết $|K|^k |P|$.
:::

::: proof
Ta dùng một phần tử $t_i \in G$ với $t_iB = B_i$ để so sánh khối $B_i$ với $B$. Ánh xạ $f(i, b) = t_ib$ là một song ánh từ $\{1, \dots, k\} \times B$ tới $X$, vì $t_i$ là một song ánh từ $B$ tới $B_i$ và các khối tạo thành một phân hoạch.

Cho $g \in G$, và gọi $\sigma \in P$ là hoán vị của $g$ trên các khối, $gB_i = B_{\sigma(i)}$. Khi đó $t_{\sigma(i)}^{-1} g t_i$ gửi $B$ tới $B$. Vậy nó nằm trong $G_{\{B\}}$ và cảm sinh một hoán vị của $B$, thuộc $K$. Gọi hoán vị đó là $g_{\sigma(i)}$. Với $b \in B$, điều này có nghĩa là
$$
g \, f(i, b) = g t_i b = t_{\sigma(i)} (t_{\sigma(i)}^{-1} g t_i) b = t_{\sigma(i)} (g_{\sigma(i)}b) = f(\sigma(i), g_{\sigma(i)}b) .
$$
Vậy sau khi đổi tên các điểm bằng $f$, hoán vị $g$ là hoán vị mà $((g_1, \dots, g_k), \sigma)$ cảm sinh theo @eq:prim-wreath-action. Tác động của $K \wr P$ là trung thành: một phần tử giữ cố định mọi cặp $(i, b)$ có $\sigma = 1$ và mọi $g_j = 1$. Vậy $K \wr P$ là một nhóm hoán vị của tập các cặp, và nó chứa ảnh của $G$. Cấp của nó là $|K|^k |P|$, và khẳng định cuối cùng là định lý Lagrange.
:::

Với hai cách tráo hoàn hảo, $k = 6$ và $|B| = 2$, nên $K = S_2$. Chương trình tính nhóm trên sáu khối. Nhóm này có các quỹ đạo $6, 5, 4$ dọc theo chuỗi của nó và có cấp 120. Vậy nhóm của hai cách tráo này có cấp chia hết $2^6 \cdot 120 = 7680$. Số này đúng là cấp mà chương trình đã tìm được, nên nhóm là cả tích vòng hoa $S_2 \wr P$. Mục 1.7 cho biết $P$ là nhóm nào. Với mọi cỡ của cỗ bài, người ta đã biết nhóm của hai cách tráo hoàn hảo [@diaconis1983].

Định lý này giải thích từ "nguyên thủy". Một nhóm không nguyên thủy nằm trong một tích vòng hoa của các nhóm có bậc nhỏ hơn.

::: check chk:prim-algorithm
1. Chạy @alg:prim-minimal-block cho nhóm sinh bởi $t \mapsto t + 1$ trên $\mathbb{Z}/12$ với hai điểm 0 và 8. Có bao nhiêu cặp vào hàng đợi?
2. @thm:prim-imprimitive nói gì về $D_6$ và ba cặp đỉnh đối diện? Hãy so sánh các cấp.
3. Một nhóm bắc cầu trên 15 điểm có một khối gồm 3 điểm. Cấp lớn nhất mà nó có thể có là bao nhiêu?
:::
