---
title: Cầu phương thích nghi
source: content/C1-numerical-analysis/06-quadrature/07-qdr-adaptive.md
source_hash: "7484bd92"
translator: agent
reviewed_by: ""
---

Hàm $f(x) = 1/((x - 0.3)^{2} + 10^{-4})$ trên $[0, 1]$ có một đỉnh cao $10^{4}$ và rộng khoảng $0.01$ tại $x = 0.3$, và nó trơn và nhỏ ở mọi chỗ khác. Tích phân của nó là $I \approx 309.4$. Công thức Simpson ghép với $n = 256$ khoảng có sai số tương đối $1.8 \cdot 10^{-4}$, và nó cần $n = 512$ để đạt $2.2 \cdot 10^{-8}$. Phần lớn các giá trị đó bị tiêu ở nơi $f$ gần như hằng. Một chương trình tốt tìm ra đỉnh từ các giá trị của $f$ và chỉ đặt các khoảng nhỏ ở đó.

## Hai công thức cho một ước lượng sai số

Cho $S_1$ là công thức Simpson trên một khoảng $[a, b]$ độ rộng $H$, và cho $S_2$ là tổng của công thức Simpson trên hai nửa. Theo @prop:qdr-interpolatory và nhân Peano của công thức Simpson trong @sec:qdr-peano,
$$ I - S_1 = -\frac{H^{5}}{2880} f''''(\xi_1) , \qquad I - S_2 = -\frac{H^{5}}{2 \cdot 16 \cdot 2880} \bigl( f''''(\xi_2) + f''''(\xi_3) \bigr) . $$
Nếu $f''''$ gần như hằng trên $[a, b]$ thì sai số thứ hai khoảng bằng $\frac{1}{16}$ sai số thứ nhất. Khi đó $S_2 - S_1 = (I - S_1) - (I - S_2) \approx 15 (I - S_2)$, nên
$$ I - S_2 \approx \frac{S_2 - S_1}{15} . $$ {#eq:qdr-adaptive-estimate}
Hiệu của hai số được tính ước lượng sai số của số tốt hơn. Cộng ước lượng vào $S_2$ là một bước ngoại suy Richardson, và kết quả $S_2 + (S_2 - S_1)/15$ là công thức Boole trên năm điểm, với bậc chính xác 5.

::: definition def:qdr-adaptive (Cầu phương thích nghi)
**Cầu phương thích nghi** là một phương pháp tính $\int_a^b f$ đến một dung sai cho trước bằng cách áp dụng một công thức cơ sở và một ước lượng sai số trên các khoảng con, và chỉ chia các khoảng con có ước lượng quá lớn. Các khoảng con được chọn từ các giá trị của $f$ trong quá trình tính.
:::

::: lean def:qdr-adaptive
:::

Dạng đơn giản nhất chia bằng đệ quy. Mỗi nửa nhận một nửa dung sai.

::: algorithm alg:qdr-adaptive-simpson (Simpson thích nghi)
1. procedure $\mathrm{AS}(a, b, \mathit{tol})$
2. | $m \leftarrow (a + b)/2$, $S_1 \leftarrow$ Simpson trên $[a, b]$, $S_2 \leftarrow$ Simpson trên $[a, m]$ cộng Simpson trên $[m, b]$
3. | $\delta \leftarrow S_2 - S_1$
4. | if $\lvert \delta \rvert \le 15 \, \mathit{tol}$
5. | | return $S_2 + \delta/15$
6. | else
7. | | return $\mathrm{AS}(a, m, \mathit{tol}/2) + \mathrm{AS}(m, b, \mathit{tol}/2)$
:::

Bản Go truyền xuống các giá trị của $f$ tại hai đầu và điểm giữa, nên mỗi lời gọi chỉ tính hai giá trị mới tại các điểm một phần tư. Một giới hạn độ sâu 50 dừng phép đệ quy với các hàm không khả tích.

```go file=examples/C1/quad/quad.go region=adaptive-simpson
m := (a + b) / 2
lm, rm := f((a+m)/2), f((m+b)/2)
*calls += 2
left := (m - a) / 6 * (fa + 4*lm + fm)
right := (b - m) / 6 * (fm + 4*rm + fb)
diff := left + right - whole // about 15 times the error of left + right
if depth <= 0 || math.Abs(diff) <= 15*tol {
    return left + right + diff/15
}
return simpson(f, a, m, fa, lm, fm, left, tol/2, depth-1, calls) +
    simpson(f, m, b, fm, rm, fb, right, tol/2, depth-1, calls)
```

Ở độ sâu $k$, khoảng có độ rộng $(b - a)/2^{k}$ và dung sai $\mathit{tol}/2^{k}$, nên mỗi khoảng được chấp nhận $J$ có dung sai $\mathit{tol} \, \lvert J \rvert / (b - a)$. Nếu mọi ước lượng @eq:qdr-adaptive-estimate đều đúng thì tổng các sai số của các khoảng được chấp nhận không quá $\mathit{tol}$. Phép thử Go kiểm tra điều này trên năm tích phân.

Ví dụ: với đỉnh ở trên và $\mathit{tol} = 10^{-6} I$, chương trình dùng 337 giá trị của $f$ trên 84 khoảng và trả về sai số tương đối $6.5 \cdot 10^{-8}$. @fig:qdr-adaptive cho thấy các khoảng. Khoảng rộng nhất rộng gấp 512 lần khoảng hẹp nhất.

::: figure fig:qdr-adaptive {fig=c1-qdr-adaptive width=0.9}
Simpson thích nghi với $f(x) = 1/((x - 0.3)^{2} + 10^{-4})$ trên $[0, 1]$ với dung sai $10^{-6} I$. Đường cong là $f$ theo thang lôgarit, và các vạch bên dưới nó là các đầu mút của 84 khoảng được chấp nhận. Chúng dồn lại gần đỉnh tại $0.3$ và cách xa nhau gần hai đầu.
:::

Ví dụ: với $f(x) = \sqrt{x}$ trên $[0, 1]$, công thức Simpson ghép chỉ hội tụ như $n^{-3/2}$, với sai số $3.9 \cdot 10^{-8}$ khi $n = 16384$. Simpson thích nghi với $\mathit{tol} = 10^{-6}$ có sai số $2.0 \cdot 10^{-8}$ với 105 giá trị, và với $\mathit{tol} = 10^{-10}$, sai số $2.8 \cdot 10^{-14}$ với 985 giá trị. Trên $[0, h]$, ước lượng @eq:qdr-adaptive-estimate quá nhỏ một hệ số cố định (@exr:qdr-adaptive-hand), nhưng các khoảng ở đó trở nên ngắn đến mức dung sai vẫn được đáp ứng.

## Khi nào nó thất bại

Ước lượng @eq:qdr-adaptive-estimate giả thiết rằng $f''''$ gần như hằng trên khoảng. Trên một khoảng lớn, điều này có thể sai, và khi đó chương trình dừng quá sớm.

Phản ví dụ: lấy $f(x) = e^{-10^{4}(x - 0.3)^{2}}$ trên $[0, 1]$. Tích phân của nó là $\sqrt{\pi}/100 \approx 0.0177$. Lời gọi đầu tiên xét năm điểm $0, \frac{1}{4}, \frac{1}{2}, \frac{3}{4}, 1$, như trong @fig:qdr-spike-miss. Giá trị lớn nhất ở đó là $f(\frac{1}{4}) = e^{-25} \approx 1.4 \cdot 10^{-11}$, nên $S_1$ và $S_2$ đều rất nhỏ và khớp nhau. Phép kiểm tra qua ngay, và chương trình trả về $4.9 \cdot 10^{-12}$ sau 5 giá trị, với mọi dung sai xuống đến $10^{-10}$. Câu trả lời sai ở mọi chữ số.

::: figure fig:qdr-spike-miss {fig=c1-qdr-spike-miss width=0.8}
Hàm $e^{-10^{4}(x - 0.3)^{2}}$ trên $[0, 1]$ và năm điểm mà Simpson thích nghi xét đầu tiên. Không điểm nào gần gai nhọn, nên chương trình thấy một hàm bằng không.
:::

Không chương trình nào chỉ dùng hữu hạn giá trị của $f$ có thể tránh được điều này. Cho các điểm mà một công thức dùng trên một $f$ nào đó, hãy thêm vào $f$ một gai nhọn hẹp giữa hai điểm trong số đó; công thức thấy cùng các giá trị và trả về cùng một số. Chương trình phải dừng dựa trên bằng chứng có thể sai. Các chương trình tốt giảm rủi ro bằng nhiều điểm xuất phát hơn và một phép kiểm tra toàn cục [@gander2000].

::: pitfall pit:qdr-adaptive-trust
Ước lượng sai số của một chương trình thích nghi là một ước lượng, không phải một cận. Một sai số trả về nhỏ hơn dung sai chỉ có nghĩa là các công thức khớp nhau trên các điểm chúng đã thấy. Hãy thử chương trình trên lớp các hàm dưới dấu tích phân mà bạn cần, và chia khoảng tại các đỉnh, các điểm gãy và các điểm kỳ dị đã biết.
:::

## Các công thức Gauss-Kronrod

Các chương trình thư viện dùng các công thức Gauss thay cho Simpson, nhưng hai công thức Gauss không có nút chung, nên ước lượng sai số sẽ tốn gấp đôi số giá trị. Ý tưởng của Kronrod là thêm $n + 1$ nút vào $n$ nút Gauss và chọn chúng, cùng với cả $2n + 1$ trọng số, để có bậc cao nhất. Công thức mới có bậc ít nhất $3n + 1$, và hiệu của hai công thức ước lượng sai số của công thức Gauss. Thư viện QUADPACK dùng cặp với 7 và 15 nút và giữ một danh sách các khoảng. Nó chia tiếp khoảng có ước lượng lớn nhất và dừng khi tổng các ước lượng nhỏ hơn dung sai [@piessens1983].

## Các hàm dưới dấu tích phân kỳ dị

Một điểm kỳ dị khả tích tại một đầu làm chậm mọi công thức của chương này. Các chương trình thích nghi chia nhỏ gần nó, như với $\sqrt{x}$ ở trên, nhưng một phép đổi biến rẻ hơn khi đã biết loại kỳ dị, như @fig:qdr-singular đã cho thấy. Với $x = t^{2}$, tích phân của $\sqrt{x}$ trở thành $\int_0^1 2t^{2} \, dt$, và Simpson chính xác trên nó.

## Nhiều chiều

Một tích phân kép trên một hình vuông có thể được tính bằng một công thức tích: nếu $\sum_i w_i g(x_i)$ là một công thức với $m$ nút trên $[0, 1]$ thì
$$ \int_0^1 \!\! \int_0^1 f(x, y) \, dx \, dy \approx \sum_{i = 1}^{m} \sum_{j = 1}^{m} w_i w_j f(x_i, y_j) $$
dùng $m^{2}$ giá trị. Trong số chiều $d$, công thức tích dùng $m^{d}$ giá trị. Với $e^{x_1 + \dots + x_d}$ trên hình lập phương đơn vị, Gauss dạng tích với $m = 5$ có sai số tương đối nhỏ hơn $10^{-11}$ với $d \le 10$, với khoảng $10^{7}$ giá trị trong số chiều 10 (@fig:qdr-dimension).

::: figure fig:qdr-dimension {fig=c1-qdr-dimension width=0.85}
Số nút $m^{d}$ của một công thức tích với $m = 3, 5, 10$ nút theo mỗi hướng theo số chiều $d$, trên thang lôgarit. Đường nét đứt tại $10^{9}$ là khoảng số giá trị mà một máy tính cho trong vài giây.
:::

Đây là lời nguyền của số chiều. Với tổng cộng $N$ giá trị, một công thức có sai số $O(m^{-p})$ trong một chiều có $m = N^{1/d}$, và sai số của nó là $O(N^{-p/d})$. Các phương pháp Monte Carlo lấy trung bình $f$ tại $N$ điểm ngẫu nhiên, và sai số của chúng giảm như $N^{-1/2}$ trong mọi số chiều. Chúng là chủ đề của tập C13, Phương pháp Monte Carlo.

::: check chk:qdr-adaptive
1. Công thức Simpson trên $[0, 1]$ cho $S_1 = 0.75$ và hai nửa cho $S_2 = 0.74$. Hãy ước lượng sai số của $S_2$ và cho giá trị đã cải thiện.
2. Vì sao @alg:qdr-adaptive-simpson truyền $\mathit{tol}/2$ cho mỗi nửa?
3. Cho một hàm trên $[0, 1]$, khác không, mà lời gọi đầu tiên của Simpson thích nghi chỉ thấy các giá trị không.
4. Một công thức Gauss dạng tích với 5 nút theo mỗi hướng được dùng trong số chiều 12. Nó cần bao nhiêu giá trị của $f$?
:::
