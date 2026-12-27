---
title: "Dưới 3/2, và tính toán"
source: content/C7-combinatorial-optimization/12-travelling-salesman/09-trsp-computing.md
source_hash: "2cbd8b51"
translator: agent
reviewed_by: ""
---

## Một bước tí hon

Từ năm 1976 đến năm 2020, không ai có một thuật toán cho mọi thể hiện mêtric với tỉ số dưới $\frac32$. Rồi Karlin, Klein và Oveis Gharan viết câu này: “Với một $\varepsilon > 10^{-36}$ nào đó, chúng tôi đưa ra một thuật toán xấp xỉ ngẫu nhiên với tỉ số $3/2 - \varepsilon$ cho TSP mêtric” [@karlinkleinoveisgharan2021]. TSP là tên viết tắt trong tiếng Anh của bài toán của ta. Bước này quá nhỏ, không thể thấy được trong bất kỳ lộ trình nào. Nhưng nó chứng minh rằng $\frac32$ không phải là giới hạn. @fig:trsp-history cho thấy độ lớn của nó.

Thuật toán chỉ thay đổi một thứ trong @alg:trsp-christofides: cái cây. Trong Mục 12.5 ta đã thấy rằng $\frac{n-1}{n} x$ là một tổ hợp lồi của các cây khung. Vậy hãy coi tổ hợp lồi này là một quy tắc ngẫu nhiên, và chọn ngẫu nhiên một cây theo các trọng số này. Chi phí kỳ vọng của nó nhiều nhất là $\operatorname{sub}$, tốt gần như trước. Bây giờ hãy nhớ lại bước hào phóng trong chứng minh. Điểm $\frac12 x$ có giá trị 1 trên mỗi lát cắt với $x(\delta(U)) = 2$, nhưng một tập nối chỉ cần điều này nếu mỗi phía của lát cắt có một số lẻ đỉnh lẻ. Với một cây ngẫu nhiên, nhiều lát cắt trong số này là chẵn với một xác suất nào đó. Khi đó ta có thể giảm $\frac12 x$ một chút ở đấy. Phần khó là làm điều này cho mọi lát cắt cùng một lúc, và phải chọn tổ hợp lồi thật cẩn thận. Cận này là cận cho chi phí kỳ vọng của lộ trình.

Các bài báo sau đó đi thêm ba bước. Cũng các tác giả ấy chứng minh rằng chi phí kỳ vọng nhiều nhất bằng $\frac32 - \varepsilon$ lần $\operatorname{sub}$, nên khe nguyên cũng nhỏ hơn $\frac32$ [@karlinkleinoveisgharan2022]. Họ loại bỏ yếu tố ngẫu nhiên khỏi thuật toán [@karlinkleinoveisgharan2023]. Gurvits, Klein và Leake đưa ra một phân tích ngắn hơn với số lớn hơn $\varepsilon = 2.18 \cdot 10^{-34}$ [@gurvitskleinleake2024]. Ta phát biểu tất cả các kết quả này mà không chứng minh. Một bản thảo ngày 28 tháng 9 năm 2026 tuyên bố một phần lợi trên $2.78 \cdot 10^{-18}$ cho một thuật toán ngẫu nhiên và cho khe nguyên [@song2026]. Ngày 27 tháng 12 năm 2026, nó chưa qua người phản biện nào, và không có gì trong chương này dùng nó.

::: figure fig:trsp-history {fig=c7-trsp-history width=0.95}
Số $\varepsilon$ trong tỉ số tốt nhất đã biết $\frac32 - \varepsilon$ cho mọi thể hiện mêtric, trên thang lôgarit. Trước năm 2020 chỉ có chính tỉ số $\frac32$, vẽ thành đường nét đứt ở dưới cùng. Các hình vuông đặc là các kết quả đã qua bình duyệt. Hình tròn rỗng là tuyên bố năm 2026 chưa qua người phản biện, cho một thuật toán và cho bài toán nới lỏng. Đường ở trên cùng là phần lợi $\frac16$ ứng với giả thuyết $\frac43$.
:::

Cũng có một giới hạn từ phía bên kia. Nếu P $\neq$ NP, không thuật toán đa thức nào cho bài toán mêtric có tỉ số dưới $\frac{123}{122}$, và với chi phí có chiều thì không thuật toán nào có tỉ số dưới $\frac{75}{74}$ [@karpinskilampisschmied2015]. Vậy trong khoảng từ $1.008$ đến gần $1.5$, không ai biết tỉ số tốt nhất có thể là bao nhiêu.

## Một bản đồ, có chứng minh

Một tỉ số là một mức bảo đảm cho mọi bản đồ. Nếu bạn có một bản đồ, bạn muốn có lộ trình tốt nhất và một chứng minh. Bài toán nới lỏng theo lộ trình con cho một cận dưới thường chỉ lệch không quá một phần trăm. Nhánh và cắt khép nốt phần còn lại (@alg:tuni-branch-and-cut).

::: algorithm alg:trsp-branch-and-cut (Nhánh và cắt cho các lộ trình) {lean="none: được kiểm tra bằng các phép thử Go"}
Đầu vào: một thể hiện mêtric có các chi phí là số nguyên, và một lộ trình $C$ bất kỳ. Một *nút* gồm một tập các cặp phải được dùng, một tập các cặp không được dùng, và các bất đẳng thức lát cắt đã tìm được cho đến lúc này.

1. Bắt đầu với một danh sách chứa một nút, không có cặp nào bị cố định và không có nhát cắt nào.
2. Nếu danh sách rỗng, trả về $C$. Nếu không, lấy một nút ra khỏi danh sách.
3. Giải bài toán quy hoạch với các phương trình bậc, các cặp bị cố định và các nhát cắt của nút. Nếu giá trị của nó lớn hơn $c(C) - 1$, lưu nghiệm đối ngẫu và về bước 2. Nếu nó không có nghiệm, bài toán đối ngẫu của nó không bị chặn, vì $c \ge 0$. Lưu một nghiệm đối ngẫu có giá trị trên $c(C) - 1$ và về bước 2.
4. Gọi $x$ là nghiệm. Tìm một lát cắt nhỏ nhất với các khả năng thông qua $x$. Nếu giá trị của nó dưới 2, thêm bất đẳng thức của nó vào nút, và về bước 3.
5. Nếu $x$ nguyên, nó là một lộ trình ngắn hơn. Đặt nó vào chỗ của $C$, và về bước 3.
6. Chọn một cặp $e$ có $x_e$ là phân số. Đưa hai bản sao của nút vào danh sách: một bản phải dùng $e$, và một bản không được dùng nó. Về bước 2.
:::

Đây là phương pháp của Mục 7.9 với các nhát cắt của bài toán nới lỏng theo lộ trình con, và nó đúng theo @prop:tuni-branch-correct. Mọi chi phí là số nguyên, nên một giá trị trên $c(C) - 1$ có nghĩa là không lộ trình nào của nút ngắn hơn $C$. Mỗi lần thực hiện bước 5 làm $C$ ngắn đi ít nhất 1.

Nhưng ta có buộc phải tin chương trình không? Nó có một phương pháp đơn hình, một lát cắt nhỏ nhất và một danh sách với các bản sao. Một lỗi ở một trong những phần này có thể làm một nút bị đóng quá sớm. Vì vậy chương trình viết ra một chứng minh, và một chương trình nhỏ thứ hai đọc nó. Chứng minh này là một cây nhị phân gồm các nút. Với mỗi nút không có con, nó có các giá $p_v$ và các bề rộng $y_U \ge 0$, như trong @eq:trsp-dual.

::: proposition prop:trsp-certificate (Chứng minh ấy cho thấy điều gì) {lean="none: được kiểm tra bằng các phép thử Go"}
Cho $F$ là tập các cặp phải được dùng trong một nút, và cho $D$ là tập các cặp không được dùng. Cho $p_v$ là các số bất kỳ, và cho $y_U \ge 0$ với một số tập $\emptyset \neq U \subsetneq V$. Đặt
$$ r_{uv} = c(uv) - p_u - p_v - \sum_{U \,:\, uv \in \delta(U)} y_U . $$ {#eq:trsp-rest}
Khi đó mỗi lộ trình của nút này có chi phí ít nhất là
$$ 2 \sum_v p_v + 2 \sum_U y_U + \sum_{e \in F} r_e + \sum_{e \notin F \cup D} \min(0, r_e) . $$
:::

::: proof
Cho $C$ là một lộ trình chứa $F$ và không chứa cặp nào của $D$. Cộng @eq:trsp-rest trên $n$ cạnh của $C$. Mỗi đỉnh có hai cạnh trong $C$, nên
$$ c(C) = 2 \sum_v p_v + \sum_U y_U \lvert C \cap \delta(U) \rvert + \sum_{e \in C} r_e . $$
Lộ trình vượt qua mỗi lát cắt ít nhất hai lần, và $y_U \ge 0$. Mọi cặp của $F$ đều nằm trong $C$. Các cặp khác của $C$ không nằm trong $D$, và mỗi cặp đó góp ít nhất $\min(0, r_e)$.
:::

Chương trình thứ hai chỉ cần công thức này. Nó không biết các con số đã được tìm ra như thế nào. Các con số là phân số, nên không có sai số làm tròn.

```go file=examples/C7/tour/proof.go region=proof
var visit func(k int) error
visit = func(k int) error {
    node := nodes[k]
    if node.In > 0 { // each tour uses the pair or does not use it
        if _, twice := fixed[node.Branch]; twice || node.In <= k || node.Out <= k || node.In == node.Out {
            return fmt.Errorf("node %d does not split its tours", k)
        }
        for child, in := range map[int]bool{node.In: true, node.Out: false} {
            fixed[node.Branch] = in
            if err := visit(child); err != nil {
                return err
            }
        }
        delete(fixed, node.Branch)
        return nil
    }
    bound := new(big.Rat)
    for _, p := range node.Prices {
        bound.Add(bound, p).Add(bound, p)
    }
    for i, y := range node.Widths {
        if y.Sign() < 0 || !splits(node.Sets[i]) {
            return fmt.Errorf("the set %d of the leaf %d is not allowed", i, k)
        }
        bound.Add(bound, y).Add(bound, y)
    }
    for _, e := range AllPairs(len(d)) { // all pairs, also those that no program has seen
        r := node.rest(d, e)
        if in, chosen := fixed[e]; chosen && in || !chosen && r.Sign() < 0 {
            bound.Add(bound, r)
        }
    }
    if smallest == nil || bound.Cmp(smallest) < 0 {
        smallest = bound
    }
    if !enough(bound, length) {
        return fmt.Errorf("the leaf %d gives only %s", k, bound.RatString())
    }
    return nil
}
```

## Bốn mươi thị trấn

Ta lấy 40 điểm ngẫu nhiên trong một hình vuông cạnh 1000. Các khoảng cách được làm tròn lên thành số nguyên, và cách này giữ được bất đẳng thức tam giác. Bảng cho thấy một lần chạy.

| Bước | Số |
| --- | --- |
| cây khung rẻ nhất | 4259 |
| lộ trình của @alg:trsp-christofides | 5469 |
| sau các thay đổi hai cặp | 5339 |
| cận của phép leo, 150 vòng | 5075.14 |
| giá trị của bài toán nới lỏng theo lộ trình con | 5075.5 |
| lộ trình tốt nhất | 5127 |

Việc tìm kiếm bắt đầu với lộ trình dài 5339 và cần 9 nút và 73 nhát cắt. Nó chỉ xét 154 trong 780 cặp, mỗi điểm với các điểm gần nó nhất. Sau đó chứng minh tính đến cả 780 cặp, và các cặp có $r_e$ âm được đưa vào bài toán quy hoạch để bắt đầu lại. Việc này xảy ra một lần. Cận nhỏ nhất của một nút không có con là 5126.5. Vậy không lộ trình nào có chi phí dưới 5127, và chương trình thứ hai xác nhận điều đó. Nếu ta yêu cầu nó xác nhận 5128, nó trả lời không.

Ở đây $\operatorname{opt} / \operatorname{sub} \approx 1.010$. Lộ trình đầu tiên dài quá 6.7 phần trăm, và con số này còn xa mức 50 phần trăm của trường hợp xấu nhất. Cái bảng của @thm:dyp-held-karp sẽ cần $2^{39}$ tập cho cùng nhiệm vụ này.

Các chương trình tốt nhất cũng làm như vậy với các bộ phận tốt hơn [@applegate2006]. Chúng dùng thêm nhiều họ bất đẳng thức, một họ trong đó ở @exr:trsp-comb, và những cách nhanh hơn để tìm các lộ trình tốt. Nhờ vậy chúng đạt tới 85,900 nơi. Dạng của chứng minh luôn như nhau: một danh sách các con số mà bạn cộng được.

::: check chk:trsp-computing
1. Phần lợi là $10^{-36}$, và một lộ trình tốt nhất có độ dài một năm ánh sáng, khoảng $10^{16}$ m. Hiệu giữa $\frac32$ lần và $\frac32 - 10^{-36}$ lần độ dài này lớn bao nhiêu?
2. Vì sao chương trình có thể đóng một nút khi giá trị của nó là 5126.5 và lộ trình tốt nhất có 5127?
3. Trong @prop:trsp-certificate, cho $F = D = \emptyset$, $y = 0$ và $p = 0$. Bạn được cận nào?
4. Một lộ trình tìm được nhờ may mắn có chi phí 5127. Chứng minh cho 5127 có còn cho thấy rằng nó là một lộ trình tốt nhất không?
:::
