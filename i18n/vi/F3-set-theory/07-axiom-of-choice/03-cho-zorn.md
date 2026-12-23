---
title: Bổ đề Zorn
source: content/F3-set-theory/07-axiom-of-choice/03-cho-zorn.md
source_hash: "b4ac22c1"
translator: agent
reviewed_by: ""
---

Phần lớn các chứng minh trong đại số có dùng tiên đề chọn không dựng một thứ tự tốt. Chúng lấy một đối tượng tối đại: một iđêan tối đại, một tập độc lập tối đại, một mở rộng tối đại của một thứ tự. Bổ đề Zorn cho những đối tượng như thế. Trước hết ta đặt tên cho các tập con mà trên đó một thứ tự là toàn phần.

::: definition def:cho-chain (Xích)
Cho $(P, \le)$ là một tập sắp thứ tự bộ phận. Một **xích** trong $P$ là một tập con $C \subseteq P$ sao cho $x \le y$ hoặc $y \le x$ với mọi $x, y \in C$.
:::

::: lean def:cho-chain
:::

Tập rỗng là một xích, và mỗi tập có một phần tử cũng vậy. Trong một thứ tự toàn phần, mỗi tập con là một xích. @fig:cho-chain cho thấy một xích trong các tập con của $\{1, 2, 3\}$, và hai cận trên của nó.

::: figure fig:cho-chain {fig=f3-cho-chain width=0.55}
Các tập con của $\{1, 2, 3\}$ được sắp theo quan hệ bao hàm. Xích $\emptyset \subseteq \{1\} \subseteq \{1, 2\}$ được tô màu. Các cận trên của nó là $\{1, 2\}$ và $\{1, 2, 3\}$, được khoanh vòng. Phần tử trên cùng là phần tử tối đại duy nhất.
:::

::: theorem thm:cho-zorn (Bổ đề Zorn)
Giả sử tiên đề chọn. Cho $(P, \le)$ là một tập sắp thứ tự bộ phận trong đó mỗi xích có một cận trên. Khi đó $P$ có một phần tử tối đại.
:::

Ta gọi mệnh đề này là **bổ đề Zorn**. A2, Chương 1 đã dùng nó như một tiên đề. Xích rỗng cũng có một cận trên, nên giả thiết làm cho $P$ khác rỗng.

::: proof
Giả sử $P$ không có phần tử tối đại. Cho $C$ là một xích, và cho $u$ là một cận trên của $C$. Vì $u$ không tối đại, có $v$ với $u < v$, và $v$ là một cận trên ngặt của $C$: $c < v$ với mỗi $c \in C$. Vậy tập $U(C)$ các cận trên ngặt của $C$ khác rỗng với mỗi xích $C$.

Cho $g$ là một hàm chọn cho các tập con khác rỗng của $P$. Bằng đệ quy siêu hạn, đặt $x_\alpha = g(U(\{x_\beta : \beta < \alpha\}))$, chừng nào $\{x_\beta : \beta < \alpha\}$ còn là một xích. Bằng quy nạp theo $\alpha$, nó luôn là một xích: mỗi $x_\alpha$ là một cận trên ngặt của các phần tử đứng trước, nên $x_\beta < x_\gamma$ với $\beta < \gamma$. Vậy phép đệ quy không bao giờ dừng, và $\alpha \mapsto x_\alpha$ là đơn ánh. Thu hẹp của nó lên số Hartogs $h(P)$ là một đơn ánh từ $h(P)$ vào $P$, điều này mâu thuẫn với @thm:crd-hartogs.
:::

::: lean thm:cho-zorn
:::

@fig:cho-zorn-proof cho thấy quá trình leo lên của chứng minh. Đó là chứng minh của @thm:cho-well-ordering trong một bộ áo khác: một hàm chọn thực hiện mọi lần chọn, phép đệ quy đi theo chúng, và định lý Hartogs làm cho việc leo lên phải dừng.

::: figure fig:cho-zorn-proof {fig=f3-cho-zorn-proof width=0.75}
Quá trình leo lên trong chứng minh của @thm:cho-zorn. Mỗi $x_\alpha$ là một cận trên ngặt của các điểm đứng trước nó. Tại $\omega$, các điểm $x_n$ tạo thành một xích, và $x_\omega$ nằm trên tất cả chúng. Nếu $P$ không có phần tử tối đại, việc leo lên sẽ đi qua mọi số thứ tự nhỏ hơn $h(P)$.
:::

Để dùng bổ đề Zorn, bạn kiểm tra rằng mỗi xích có một cận trên. Với một họ tập được sắp theo quan hệ bao hàm, hợp của xích là ứng viên thường dùng. Sau đó bạn chỉ ra rằng một phần tử tối đại chính là đối tượng bạn muốn. Với một poset hữu hạn thì không cần tiên đề chọn: thuật toán tiếp theo đọc các điểm theo một thứ tự, và giữ lại mỗi điểm so sánh được với mọi điểm đã giữ.

::: algorithm alg:cho-maximal-chain (Một xích tối đại của một poset hữu hạn)
1. cho một tập sắp thứ tự bộ phận hữu hạn $(P, \le)$
2. liệt kê các điểm của $P$ thành $p_1, \dots, p_n$
3. đặt $C = \emptyset$
4. với $i = 1, \dots, n$: nếu $p_i$ so sánh được với mỗi điểm của $C$, thêm $p_i$ vào $C$
5. trả về $C$
:::

Kết quả là một xích, vì mỗi điểm được thêm vào so sánh được với các điểm trước. Nó là tối đại: một điểm $p_i$ mà vòng lặp loại bỏ thì không so sánh được với một điểm nào đó của $C$ ở bước $i$, và điểm đó ở lại trong $C$. Gói `examples/F3/zorn` đọc các điểm theo thứ tự của một mở rộng tuyến tính, từ @alg:cho-linear-extension của Mục 7.5:

```go file=examples/F3/zorn/zorn.go region=chain
var chain []int
for _, x := range LinearExtension(p) {
    ok := true
    for _, c := range chain {
        if !p.Comparable(x, c) {
            ok = false // x is not comparable to a point kept
            break
        }
    }
    if ok {
        chain = append(chain, x)
    }
}
return chain
```

Trong một poset vô hạn, cùng vòng lặp đó chạy trên một thứ tự tốt của $P$, và thứ tự tốt này cần tiên đề chọn. Đây là nguyên lý cực đại Hausdorff của Mục 7.5.

::: check chk:cho-zorn
1. Hãy tìm các phần tử tối đại của tập $\{2, 3, 4, 5, 6, 7, 8, 9\}$ được sắp theo quan hệ chia hết. Hãy đưa ra một xích có ba phần tử.
2. Trong $\omega$ với thứ tự thông thường, mỗi xích là một tập các số tự nhiên. Những xích nào có một cận trên trong $\omega$? Vì sao bổ đề Zorn không áp dụng được?
3. Cho $P$ là tập các tập con hữu hạn của $\omega$, được sắp theo quan hệ bao hàm. Giả thiết nào của bổ đề Zorn không thỏa?
:::
