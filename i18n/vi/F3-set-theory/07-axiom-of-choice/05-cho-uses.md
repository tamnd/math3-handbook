---
title: Bổ đề Zorn trong thực hành
source: content/F3-set-theory/07-axiom-of-choice/05-cho-uses.md
source_hash: "84330300"
translator: agent
reviewed_by: ""
---

Mục này áp dụng bổ đề Zorn ba lần. Mỗi chứng minh có cùng một dáng. Bạn sắp một họ các đối tượng bộ phận theo quan hệ bao hàm, chỉ ra rằng hợp của một xích lại là một đối tượng bộ phận, và chỉ ra rằng một đối tượng bộ phận tối đại là đầy đủ.

## Mở rộng tuyến tính

Một mở rộng tuyến tính của một thứ tự bộ phận $\le$ trên một tập $A$ là một thứ tự toàn phần $\preceq$ trên $A$ chứa nó: $x \le y$ kéo theo $x \preceq y$. Với các tập hữu hạn, thuật toán tiếp theo dựng một mở rộng như thế mà không cần tiên đề chọn.

::: algorithm alg:cho-linear-extension (Một mở rộng tuyến tính của một poset hữu hạn)
1. cho một tập sắp thứ tự bộ phận hữu hạn $(A, \le)$
2. đặt $L$ là danh sách rỗng
3. trong khi có một điểm của $A$ không thuộc $L$: thêm vào cuối $L$ một điểm tối tiểu trong số các điểm không thuộc $L$
4. trả về $L$
:::

Mỗi poset hữu hạn khác rỗng có một phần tử tối tiểu, nên bước 3 luôn tìm được một điểm. Nếu $x < y$ thì $y$ không tối tiểu chừng nào $x$ còn lại, nên $x$ đứng trước. Gói `examples/F3/zorn` lấy điểm tối tiểu nhỏ nhất ở mỗi bước, để kết quả giống nhau ở mỗi lần chạy:

```go file=examples/F3/zorn/zorn.go region=linext
left := make([]bool, p.N) // the points not yet listed
for x := range left {
    left[x] = true
}
var out []int
for len(out) < p.N {
    for x := 0; x < p.N; x++ {
        if left[x] && minimalIn(p, left, x) {
            out = append(out, x) // x is minimal among the points left
            left[x] = false
            break
        }
    }
}
return out
```

@fig:cho-szpilrajn cho thấy kết quả trên các ước của $12$. Cùng gói đó đếm các mở rộng tuyến tính của một poset có $n$ điểm, duyệt qua các tập đóng xuống dưới, có nhiều nhất $2^n$ tập. Các ước của $12$ có $5$ mở rộng như thế. Với các tập vô hạn, bổ đề Zorn thay cho vòng lặp.

::: figure fig:cho-szpilrajn {fig=f3-cho-szpilrajn width=0.55}
Các ước của $12$ được sắp theo quan hệ chia hết, và mở rộng tuyến tính $1, 2, 3, 4, 6, 12$ mà @alg:cho-linear-extension cho. Thứ tự chia hết có tất cả $5$ mở rộng tuyến tính.
:::

::: theorem thm:cho-szpilrajn (Định lý mở rộng của Szpilrajn)
Giả sử tiên đề chọn. Mỗi thứ tự bộ phận trên một tập $A$ có một mở rộng tuyến tính.
:::

::: proof
Cho $R$ là một thứ tự bộ phận trên $A$. Cho $P$ là tập các thứ tự bộ phận trên $A$ chứa $R$, được sắp theo quan hệ bao hàm. Nó chứa $R$. Cho $C$ là một xích khác rỗng trong $P$, và đặt $S = \bigcup C$. Hai cặp bất kỳ của $S$ nằm trong cùng một phần tử của $C$, vì $C$ là một xích. Vậy $S$ phản xạ, phản đối xứng và bắc cầu, và $S \in P$ là một cận trên của $C$. Theo bổ đề Zorn, $P$ có một phần tử tối đại $M$.

Giả sử $M$ không toàn phần. Lấy $a$, $b$ sao cho không có $a \mathrel{M} b$ và cũng không có $b \mathrel{M} a$. Đặt

$$
M' = M \cup \{(x, y) : x \mathrel{M} a \text{ và } b \mathrel{M} y\}.
$$

Khi đó $M'$ chứa $(a, b)$, nên nó lớn hơn $M$. @exr:cho-szpilrajn-step yêu cầu bạn kiểm tra rằng $M'$ là một thứ tự bộ phận. Điều này mâu thuẫn với tính tối đại của $M$. Vậy $M$ toàn phần, và nó là một mở rộng tuyến tính của $R$.
:::

::: lean thm:cho-szpilrajn
:::

Edward Szpilrajn đã chứng minh định lý này vào năm 1930 [@szpilrajn1930].

## Đặc trưng hữu hạn

Nhiều họ tập có dạng sau: một tập thuộc họ đúng khi mỗi phần hữu hạn của nó thuộc họ.

::: definition def:cho-finite-character (Đặc trưng hữu hạn)
Một họ $\mathcal{F}$ các tập có **đặc trưng hữu hạn** nếu với mỗi tập $X$, $X \in \mathcal{F}$ khi và chỉ khi mỗi tập con hữu hạn của $X$ thuộc $\mathcal{F}$.
:::

::: lean def:cho-finite-character
:::

Các xích của một poset tạo thành một họ có đặc trưng hữu hạn, vì một tập là một xích khi mỗi tập con hai phần tử của nó là xích. Các tập độc lập của một đồ thị cũng vậy, và các tập độc lập tuyến tính của một không gian vectơ cũng vậy. Một họ khác rỗng có đặc trưng hữu hạn chứa $\emptyset$, vì $\emptyset$ là một tập con hữu hạn của mỗi phần tử của họ.

::: proposition prop:cho-tukey (Bổ đề Tukey)
Giả sử tiên đề chọn. Mỗi họ khác rỗng có đặc trưng hữu hạn có một phần tử tối đại theo quan hệ bao hàm.
:::

Ta gọi mệnh đề này là **bổ đề Tukey**.

::: proof
Sắp $\mathcal{F}$ theo quan hệ bao hàm. Xích rỗng có cận trên $\emptyset \in \mathcal{F}$. Cho $C$ là một xích khác rỗng trong $\mathcal{F}$, và đặt $U = \bigcup C$. Với một tập con hữu hạn $\{u_1, \dots, u_k\}$ của $U$, mỗi $u_j$ nằm trong một $X_j \in C$ nào đó. Các tập $X_1, \dots, X_k$ lồng nhau, nên tập lớn nhất trong chúng chứa mọi $u_j$. Vậy mỗi tập con hữu hạn của $U$ là tập con của một phần tử của $C$, và nó thuộc $\mathcal{F}$ theo đặc trưng hữu hạn. Vậy $U \in \mathcal{F}$. Theo bổ đề Zorn, $\mathcal{F}$ có một phần tử tối đại.
:::

::: lean prop:cho-tukey
:::

::: proposition prop:cho-hausdorff (Nguyên lý cực đại Hausdorff)
Giả sử tiên đề chọn. Trong mỗi tập sắp thứ tự bộ phận, mỗi xích là tập con của một xích tối đại.
:::

Ta gọi mệnh đề này là **nguyên lý cực đại Hausdorff**.

::: proof
Cho $C$ là một xích trong $P$. Cho $\mathcal{F}$ là họ các tập $X \subseteq P \setminus C$ sao cho $C \cup X$ là một xích. Nó chứa $\emptyset$, và nó có đặc trưng hữu hạn, vì $C \cup X$ là một xích khi $C \cup X_0$ là một xích với mỗi $X_0 \subseteq X$ hữu hạn. Theo bổ đề Tukey, $\mathcal{F}$ có một phần tử tối đại $X$, và $C \cup X$ là một xích tối đại chứa $C$.
:::

::: lean prop:cho-hausdorff
:::

::: example ex:cho-independent-set (Một tập độc lập tối đại)
Một tập đỉnh của một đồ thị là độc lập nếu không có cạnh nào nối hai đỉnh của nó. Một tập là độc lập khi và chỉ khi mỗi tập con hai phần tử của nó là độc lập, nên các tập độc lập có đặc trưng hữu hạn. Theo bổ đề Tukey, mỗi đồ thị có một tập độc lập tối đại. Với một đồ thị hữu hạn, vòng lặp tham lam của @alg:cho-maximal-chain, với “không kề nhau” thay cho “so sánh được”, tìm ra một tập như thế mà không cần tiên đề chọn.
:::

Hausdorff đã phát biểu nguyên lý cực đại vào năm 1914, trong cuốn sách của ông về lý thuyết tập hợp [@hausdorff1914]. Kuratowski đưa ra một nguyên lý cực đại cho các họ tập vào năm 1922 [@kuratowski1922], và Zorn đề xuất nguyên lý của mình cho các chứng minh trong đại số vào năm 1935 [@zorn1935]. Tukey dùng tên “bổ đề Zorn” trong cuốn sách năm 1940 của ông [@tukey1940].

## Cơ sở của không gian vectơ {#sec:cho-hamel link=A2}

A2, Chương 1 chứng minh rằng mỗi không gian vectơ có một cơ sở, với bổ đề Zorn được lấy làm tiên đề. Bổ đề Tukey cho cùng chứng minh đó trong hai dòng. Cho $V$ là một không gian vectơ trên một trường $F$. Một tập $S \subseteq V$ là độc lập tuyến tính khi và chỉ khi mỗi tập con hữu hạn của $S$ là độc lập tuyến tính, vì một quan hệ tuyến tính chỉ dùng hữu hạn vectơ. Vậy các tập độc lập có đặc trưng hữu hạn, và bổ đề Tukey cho một tập độc lập tối đại $B$. Nếu một vectơ $v$ nằm ngoài bao tuyến tính của $B$, thì $B \cup \{v\}$ sẽ độc lập và lớn hơn. Vậy $B$ sinh ra $V$, và $B$ là một cơ sở.

Với $\mathbb{R}$ như một không gian vectơ trên $\mathbb{Q}$, A2 gọi một cơ sở như thế là một cơ sở Hamel. Chương 6 cho lực lượng của nó. Mỗi số thực là một tổ hợp hữu hạn các phần tử của $B$ với hệ số hữu tỉ, nên $\mathfrak{c} \le |B| \cdot \aleph_0$ theo @thm:crd-union-bound. Vì $B$ vô hạn, @prop:crd-max cho $|B| = \mathfrak{c}$. Cơ sở này tồn tại, nhưng không ai có thể liệt kê nó: sự tồn tại của nó đến từ tiên đề chọn.

::: check chk:cho-uses
1. Hãy chạy @alg:cho-linear-extension trên tập $\{a, b, c, d\}$ với $a < c$, $b < c$ và $b < d$. Thứ tự này có bao nhiêu mở rộng tuyến tính?
2. Họ các tập con hữu hạn của $\omega$ có đặc trưng hữu hạn không? Họ các tập có nhiều nhất $3$ phần tử thì sao?
3. Những xích tối đại nào của @fig:cho-chain chứa xích $\emptyset \subseteq \{1\}$?
:::
