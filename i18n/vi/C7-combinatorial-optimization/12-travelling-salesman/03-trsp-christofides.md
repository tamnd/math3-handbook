---
title: "Thuật toán của Christofides và Serdyukov"
source: content/C7-combinatorial-optimization/12-travelling-salesman/03-trsp-christofides.md
source_hash: "69092040"
translator: agent
reviewed_by: ""
---

## Chỉ sửa chỗ hỏng

Vì sao ta đã nhân đôi cây? Một chu trình Euler cần bậc chẵn ở mỗi đỉnh. Nhưng hãy xem cây của bản đồ. Các bậc của A đến H là 1, 4, 2, 2, 2, 1, 1, 1. Các thị trấn B, C, D và E đã ổn rồi. Chỉ có A, F, G và H có bậc lẻ. Nhân đôi cả bảy con đường tốn 31 km. Ta chỉ cần thêm một cạnh cho mỗi thị trấn trong bốn thị trấn này.

Những cạnh nào là rẻ nhất? Hãy thử với bảng của Mục 12.1 trước khi đọc tiếp. Bốn thị trấn có thể ghép thành cặp theo ba cách:
$$ AF + GH = 11 + 12 = 23, \qquad AG + FH = 15 + 14 = 29, \qquad AH + FG = 5 + 6 = 11 . $$
Vậy ta thêm AH và FG. Cây và hai cặp này có độ dài $31 + 11 = 42$, và bây giờ mỗi bậc đều chẵn. Một chu trình Euler từ A là A, B, E, D, G, F, C, B, H, A. Các lối tắt bỏ lần ghé B thứ hai, và lộ trình là A, B, E, D, G, F, C, H.

::: algorithm alg:trsp-christofides (Christofides và Serdyukov) {lean="none: phát biểu nói về một thuật toán; được kiểm tra bằng các phép thử Go"}
Đầu vào: một tập $V$ với $n \ge 3$ đỉnh và các chi phí $c \ge 0$ thỏa mãn bất đẳng thức tam giác.

1. Tìm một cây khung rẻ nhất $T$.
2. Gọi $S$ là tập các đỉnh có bậc lẻ trong $T$. Tìm một [[perfect-matching|cặp ghép hoàn hảo]] rẻ nhất $M$ của đồ thị đầy đủ trên $S$.
3. Gộp các cạnh của $T$ và của $M$ lại. Một cạnh nằm trong cả hai được tính hai lần. Tìm một chu trình Euler $W$ của đa đồ thị này.
4. Trả về các đỉnh theo thứ tự các lần ghé đầu tiên trong $W$.
:::

Đây là **thuật toán Christofides-Serdyukov**. Số đỉnh bậc lẻ là số chẵn trong mọi đồ thị, vì tổng mọi bậc bằng hai lần số cạnh. Vậy có một cặp ghép hoàn hảo trên $S$. Và $S$ không rỗng, vì một cây có ít nhất một cạnh thì có lá. @fig:trsp-christofides cho thấy bốn bước.

::: figure fig:trsp-christofides {fig=c7-trsp-christofides width=0.98}
Thuật toán trên tám thị trấn. (a) Cây khung rẻ nhất. Các hình vuông là bốn thị trấn có bậc lẻ. (b) Cặp ghép hoàn hảo rẻ nhất trên các thị trấn này, AH và FG, vẽ bằng nét đứt. (c) Chu trình Euler dài 42 km. Các số cho thứ tự của nó. (d) Lộ trình. Lối tắt từ C đến H bỏ qua thị trấn B.
:::

## Một nửa của một lộ trình

Chi phí của cặp ghép là điều mới duy nhất trong phân tích. Nó nhiều nhất bằng một nửa chi phí của một lộ trình tốt nhất. Bạn có thấy vì sao không? Hãy lấy một lộ trình tốt nhất và chỉ nhìn các thị trấn của $S$, như trong @fig:trsp-matching-half.

::: theorem thm:trsp-christofides (Christofides 1976, Serdyukov 1978) {lean="none: Mathlib không có cây khung nhỏ nhất hay cặp ghép với chi phí; được kiểm tra bằng các phép thử Go"}
@alg:trsp-christofides trả về một lộ trình có chi phí nhiều nhất là
$$ \Bigl( \frac32 - \frac1n \Bigr) \operatorname{opt} . $$
Vậy nó có tỉ số $\frac32$ cho bài toán người du lịch mêtric. Nó cần $O(n^4)$ bước.
:::

::: proof
*Câu trả lời là một lộ trình.* Đa đồ thị của bước 3 liên thông, vì nó chứa $T$. Một đỉnh của $S$ có bậc lẻ trong $T$ và được thêm một cạnh của $M$. Các đỉnh khác có bậc chẵn trong $T$ và không được thêm cạnh nào. Vậy mọi bậc đều chẵn, và có một chu trình Euler $W$ theo @thm:euler-trail. Nó ghé mọi đỉnh. Theo @lem:trsp-shortcut, các lần ghé đầu tiên lập thành một lộ trình có chi phí nhiều nhất là $c(W) = c(T) + c(M)$.

*Cây.* Một lộ trình tốt nhất bỏ đi cạnh đắt nhất của nó là một cây khung, nên $c(T) \le (1 - \frac1n) \operatorname{opt}$.

*Cặp ghép.* Cho $C$ là một lộ trình tốt nhất. Liệt kê các đỉnh của $S$ theo thứ tự của chúng trên $C$: $s_1, s_2, \dots, s_{2q}$. Theo @lem:trsp-shortcut, hành trình khép kín theo danh sách này có chi phí nhiều nhất là $c(C) = \operatorname{opt}$. Các bước của nó chia thành hai tập, xen kẽ nhau:
$$ M_1 = \{s_1 s_2, \ s_3 s_4, \ \dots, \ s_{2q-1} s_{2q}\}, \qquad M_2 = \{s_2 s_3, \ s_4 s_5, \ \dots, \ s_{2q} s_1\} . $$
Cả hai là các cặp ghép hoàn hảo trên $S$. Với $q = 1$, cả hai là cùng một cạnh, và hành trình dùng cạnh này hai lần. Ta có $c(M_1) + c(M_2) \le \operatorname{opt}$, nên một trong hai có chi phí nhiều nhất là $\frac12 \operatorname{opt}$. Cặp ghép $M$ là rẻ nhất, nên $c(M) \le \frac12 \operatorname{opt}$. Tổng nhiều nhất là $(1 - \frac1n + \frac12) \operatorname{opt}$.

*Thời gian.* Cây cần $O(n^2)$ bước. Cặp ghép cần $O(n^4)$ bước theo @thm:wmat-edmonds-weighted, vì đồ thị đầy đủ trên $S$ có nhiều nhất $n^2/2$ cạnh. Đa đồ thị có nhiều nhất $n - 1 + n/2$ cạnh, và phần còn lại là tuyến tính theo số này.
:::

::: figure fig:trsp-matching-half {fig=c7-trsp-matching-half width=0.9}
Một lộ trình tốt nhất dài 38 km, vẽ thành một vòng tròn, và bốn thị trấn A, F, G, H của $S$ là các hình vuông. Hành trình khép kín A, F, G, H dùng các lối tắt và dài $11 + 6 + 12 + 5 = 34$ km. Các bước của nó chia thành hai cặp ghép hoàn hảo: các đoạn nét liền AF, GH với 23 km, và các đoạn nét đứt FG, HA với 11 km.
:::

Trên bản đồ, cận cho cây là $31 \le \frac78 \cdot 38 = 33.25$, và cận cho cặp ghép là $11 \le 19$. Lộ trình dài 42 km, và định lý bảo đảm nhiều nhất $\frac{11}{8} \cdot 38 = 52.25$.

## Bất đẳng thức tam giác được dùng ở đâu

Chứng minh dùng bất đẳng thức này ở hai chỗ, và mỗi chỗ là một lần dùng @lem:trsp-shortcut. Chỗ thứ nhất là cuối thuật toán, khi chu trình Euler trở thành một lộ trình. Chỗ thứ hai là chứng minh về cặp ghép, khi lộ trình tốt nhất trở thành một hành trình khép kín trên $S$. Bản thân thuật toán không bao giờ thấy hành trình thứ hai này.

Nếu các chi phí đến từ một đồ thị thiếu một số con đường, có một cách thứ hai để nói $M$ làm gì. Hai cặp AH và FG tương ứng với các đường đi ngắn nhất, và các cạnh của những đường đi này lập thành một $T$-nối rẻ nhất cho tập $S$ (@thm:wmat-t-join). Ta sẽ trở lại điều này trong Mục 12.5. Ở đó một cặp ghép được so với một bài toán quy hoạch tuyến tính, và chính các $T$-nối làm cho việc này thực hiện được.

::: pitfall pit:trsp-matching-all (Cặp ghép không phải cho tất cả các thị trấn)
Một cặp ghép hoàn hảo rẻ nhất trên cả tám thị trấn có các con đường AH, BE, CF và DG với 18 km. Nó không giúp gì. Cùng với cây, nó cho các bậc 2, 5, 3, 3, 3, 2, 2, 2, và không có chu trình Euler. Chỉ các thị trấn bậc lẻ được thêm một cạnh, và số thị trấn đó là chẵn cả khi $n$ lẻ.
:::

## Chương trình

Gói `examples/C7/tour` ghép các bước lại với nhau. Cây đến từ Chương 3 và cặp ghép đến từ Mục 5.9.

```go file=examples/C7/tour/christofides.go region=christofides
n := len(d)
s := Steps{Tree: tree}
s.Odd = Odd(n, s.Tree)
s.Match = CheapestMatching(d, s.Odd)
s.Walk = Euler(n, slices.Concat(s.Tree, s.Match), 0)
s.Tour = Shortcut(s.Walk)
return s
```

Hàm `Euler` nối các hành trình khép kín lại cho đến khi mọi cạnh được dùng, như trong thuật toán Hierholzer (@alg:hierholzer). Thứ tự của các cạnh quyết định nó tìm được chu trình Euler nào, và các chu trình Euler khác nhau có thể cho các lộ trình khác nhau. Trên bản đồ, chu trình Euler của chương trình cho ABEDGFCH với 42 km, còn chu trình Euler A, B, C, F, G, D, E, B, H, A cho ABCFGDEH với 38 km. Ta có thể thử nhiều chu trình Euler hơn và giữ lộ trình tốt nhất. Định lý đúng với mỗi chu trình Euler đó.

Cải thiện lộ trình này rất dễ. Lấy lộ trình A, B, E, D, G, F, C, H và đảo ngược đoạn E, D, G, F, C. Khi đó BC và EH thay cho BE và CH, và độ dài giảm $4 + 9 - 5 - 4 = 4$ km. Kết quả ABCFGDEH dài 38 km. Trong mặt phẳng, một thay đổi như vậy bỏ đi một chỗ hai đoạn thẳng cắt nhau (@exr:trsp-crossing). Nhưng bước này không làm cho định lý có một con số tốt hơn.

::: check chk:trsp-christofides
1. Một cây khung rẻ nhất là một đường đi với $n \ge 3$ đỉnh. Thuật toán trả về gì?
2. Một cây khung rẻ nhất là một hình sao với $n - 1$ lá, và $n$ chẵn. $M$ có bao nhiêu cạnh?
3. Chứng minh hỏng ở đâu nếu một số chi phí vi phạm bất đẳng thức tam giác?
4. Thuật toán trả về một lộ trình dài 150 km cho một bản đồ có 100 thị trấn. Độ dài nhỏ nhất có thể có của một lộ trình tốt nhất là bao nhiêu?
:::
