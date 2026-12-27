---
title: "Đếm bằng cách lấy mẫu"
source: content/D14-computational-complexity/07-counting-complexity/09-shrp-sampling.md
source_hash: "80673558"
translator: agent
reviewed_by: ""
---

Đối với một số bài toán đếm, các mẫu ngẫu nhiên thay thế lời sấm của mục trước. Một mẫu là một đối tượng ngẫu nhiên lấy từ một tập mà ta biết kích thước, và ta đếm xem mẫu rơi bao nhiêu lần vào phần mà ta muốn đo.

## Các sơ đồ xấp xỉ

::: definition def:shrp-fpras (Sơ đồ xấp xỉ cho một số đếm) {lean="none: Mathlib chưa có lớp nào gồm các hàm đếm và chưa có máy xác suất chạy trong thời gian đa thức"}
Cho $f \colon \{0, 1\}^* \to \{0, 1, 2, \dots\}$. Một [[approximation-scheme-counting|**sơ đồ xấp xỉ ngẫu nhiên thời gian đa thức đầy đủ**]] cho $f$ là một máy xác suất nhận một từ $x$ và một từ $1^e$ với $e \geq 1$. Máy chạy trong thời gian đa thức theo $|x| + e$, và tính một số hữu tỉ $F$ sao cho $|F - f(x)| \leq \frac1e \, f(x)$ với xác suất ít nhất là $\frac34$.
:::

Số $e$ được viết trong hệ đơn phân. Xác suất $\frac34$ trở thành $1 - 2^{-k}$ nếu ta lấy trung vị của $O(k)$ kết quả độc lập. Với $f(x) = 0$, sơ đồ phải trả lời $0$ với xác suất ít nhất là $\frac34$. Đòi hỏi này có cái giá của nó.

::: proposition prop:shrp-no-scheme (Một sơ đồ cho #SAT) {lean="none: một mệnh đề về các máy xác suất"}
Nếu $\mathrm{\#SAT}$ có một sơ đồ xấp xỉ ngẫu nhiên thời gian đa thức đầy đủ, thì $\mathrm{NP} = \mathrm{RP}$.
:::

::: proof
Chạy sơ đồ với $e = 2$. Nếu $\varphi$ thỏa được, thì $F \geq \frac12 \mathrm{\#SAT}(\varphi) > 0$ với xác suất ít nhất là $\frac34$, còn trong trường hợp kia thì $F = 0$ với xác suất ít nhất là $\frac34$. Vậy $\mathrm{SAT} \in \mathrm{BPP}$, và $\mathrm{NP} \subseteq \mathrm{BPP}$. Khi đó $\mathrm{NP} = \mathrm{RP}$ theo @exr:bppr-np-in-bpp.
:::

## Các công thức ở dạng chuẩn tuyển

Trong mục này, một *số hạng* luôn là một hội của các literal, và một công thức ở *dạng chuẩn tuyển* là một tuyển $t_1 \vee \dots \vee t_m$ của các số hạng. Một số hạng không chứa mâu thuẫn đủ làm cho công thức thỏa được, nhưng đếm chính xác thì khó. Nếu $\varphi$ là một CNF có $n$ biến, thì $\neg \varphi$ có một dạng chuẩn tuyển với một số hạng cho mỗi mệnh đề tuyển, và có $2^n - \mathrm{\#SAT}(\varphi)$ phép gán thỏa mãn. Vậy bài toán đếm này là $\mathrm{\#P}$-đầy đủ.

Phương pháp thô sơ lấy các phép gán ngẫu nhiên và đếm các phép gán tốt. Nếu chỉ một tỉ lệ $2^{-n/2}$ trong tất cả các phép gán là tốt, thì với $n$ lớn, trong thời gian đa thức phương pháp này không gặp phép gán tốt nào, với xác suất cao (@exr:shrp-naive). R. M. Karp, M. Luby và N. Madras lấy mẫu từ một tập nhỏ hơn [@karplubymadras1989].

Ta đặt các tập của tất cả các số hạng cạnh nhau. Khi đó một phép gán thỏa mãn năm số hạng xuất hiện năm lần, và ta chỉ đếm nó một lần, tại số hạng đầu tiên mà nó thỏa mãn.

::: theorem thm:shrp-karp-luby (Karp và Luby) {lean="none: một mệnh đề về các máy xác suất chạy trong thời gian đa thức"}
Số phép gán thỏa mãn của một công thức ở dạng chuẩn tuyển có một sơ đồ xấp xỉ ngẫu nhiên thời gian đa thức đầy đủ. Với $m$ số hạng không chứa mâu thuẫn và sai số $\frac1e$, chỉ cần $8 m e^2$ mẫu là đủ.
:::

::: proof
*Các trường hợp rỗng.* Bỏ tất cả các số hạng chứa một biến cùng với phủ định của biến đó, vì không phép gán nào thỏa mãn chúng. Nếu không còn số hạng nào, trả lời $0$, và câu trả lời này là chính xác. Gọi $t_1, \dots, t_m$ là các số hạng còn lại, với $m \geq 1$, và gọi $n$ là số biến của công thức.

*Hai tập.* Gọi $S_i \subseteq \{0, 1\}^n$ là tập các phép gán thỏa mãn $t_i$. Nếu $t_i$ chứa $l_i$ biến, thì $|S_i| = 2^{n - l_i}$. Đặt
$$ U = \{ (i, a) : 1 \leq i \leq m , \ a \in S_i \} , \qquad V = \{ (i, a) \in U : a \notin S_1 \cup \dots \cup S_{i-1} \} . $$
Mỗi phép gán thỏa mãn $a$ có mặt trong đúng một cặp của $V$, là cặp ứng với số hạng đầu tiên mà $a$ thỏa mãn. Vậy $|V| = |S_1 \cup \dots \cup S_m| = s$ là số mà ta muốn tìm. Ngoài ra $|U| = \sum_i |S_i| \leq m s$, vì mỗi $S_i$ có không quá $s$ phần tử.

*Một mẫu.* Gọi $2^L$ là lũy thừa nhỏ nhất của $2$ với $2^L \geq |U|$. Một máy tung $L$ đồng xu cân đối nhận được một số $z \in \{0, \dots, 2^L - 1\}$ có phân phối đều. Nếu $z \geq |U|$, mẫu không phải là lần trúng. Nếu $z < |U|$, máy lấy cặp thứ $z$ của $U$ theo thứ tự các số hạng. Máy lần lượt trừ $|S_1|, |S_2|, \dots$ khỏi $z$ chừng nào còn trừ được, và các chữ số nhị phân của phần còn lại là giá trị của các biến tự do. Mẫu là một *lần trúng* nếu cặp này thuộc $V$. Vậy một lần trúng có xác suất $\rho = s \, 2^{-L}$. Vì $2^L < 2 |U|$, ta có
$$ \rho \geq \frac{s}{2 |U|} \geq \frac{1}{2m} . $$ {#eq:shrp-hits}

*Sai số.* Lấy $t = 8 m e^2$ mẫu độc lập, trong đó có $H$ lần trúng, và đặt $F = 2^L H / t$. Kỳ vọng của $F$ là $2^L \rho = s$, và
$$ \frac{\operatorname{Var}(F)}{s^2} = \frac{\rho (1 - \rho)}{t \rho^2} \leq \frac{1}{t \rho} \leq \frac{2m}{8 m e^2} = \frac{1}{4 e^2} . $$
Theo @thm:chebyshev-inequality, biến cố $|F - s| > \frac1e s$ có xác suất không vượt quá $e^2 \cdot \frac{1}{4 e^2} = \frac14$. Mỗi mẫu cần thời gian đa thức.
:::

Tập $U$ lớn hơn $V$ không quá $m$ lần, còn $\{0, 1\}^n$ có thể lớn hơn tới một thừa số hàm mũ.

::: example ex:shrp-karp-luby (Ba số hạng)
Cho $n = 6$ và lấy công thức
$$ (x_1 \wedge x_2 \wedge x_3 \wedge x_4) \vee (x_3 \wedge x_4 \wedge x_5 \wedge x_6) \vee (\neg x_1 \wedge x_2 \wedge x_5 \wedge x_6) . $$
Mỗi số hạng để hai biến tự do, nên $|S_1| = |S_2| = |S_3| = 4$ và $|U| = 12$. Từ $111111$ thuộc $S_1$ và $S_2$, từ $011111$ thuộc $S_2$ và $S_3$, còn $S_1 \cap S_3$ rỗng. Vậy $s = 12 - 2 = 10$. Ở đây $2^L = 16$, và một mẫu là lần trúng với xác suất $\frac{10}{16}$. Một phép gán ngẫu nhiên là tốt với xác suất $\frac{10}{64}$. Với sai số $5$ phần trăm, định lý đòi hỏi $8 \cdot 3 \cdot 400 = 9600$ mẫu.
:::

Sau đây là phương pháp dưới dạng một chương trình. Một từ gồm $n$ bit là một số. Một giá trị kiểu `Term` có hai số như vậy: `Pos` cho các biến phải bằng $1$, và `Neg` cho các biến phải bằng $0$. Phương thức `assignment` đặt các chữ số nhị phân của $z$ vào các biến tự do. Hàm `first` tìm số hạng đầu tiên mà một phép gán thỏa mãn.

```go file=examples/D14/counting/karpluby.go region=karp-luby
// KarpLuby estimates the number of assignments of n <= 50 bits that fulfil at least one term. It
// takes 8 m e^2 samples for m terms, and the error is at most 1/e with probability at least 3/4.
func KarpLuby(n int, terms []Term, e int, rng *rand.Rand) float64 {
    var good []Term // the terms without a contradiction
    var size []uint64
    var all uint64 // the number of pairs (term, assignment that fulfils it)
    for _, t := range terms {
        if t.Pos&t.Neg == 0 {
            free := n - bits.OnesCount64(t.Pos|t.Neg)
            good, size = append(good, t), append(size, 1<<free)
            all += 1 << free
        }
    }
    if len(good) == 0 {
        return 0
    }
    box := uint64(1) << bits.Len64(all-1) // the least power of 2 that is at least all
    samples, hits := 8*len(good)*e*e, 0
    for range samples {
        z := rng.Uint64() & (box - 1)
        i := 0
        for i < len(good) && z >= size[i] {
            z -= size[i]
            i++
        }
        if i < len(good) && first(good, good[i].assignment(z)) == i {
            hits++
        }
    }
    return float64(box) * float64(hits) / float64(samples)
}
```

Với mười công thức ngẫu nhiên có $20$ biến và $12$ số hạng, và với $e = 20$, sai số của chương trình lần nào cũng dưới một phần trăm.

## Mẫu và số đếm

Các số đếm cho ta các mẫu. Nếu ta đếm được số phép gán thỏa mãn của mỗi công thức, thì ta lấy được một phép gán có phân phối đều, từng bit một (@exr:shrp-sampling). Theo chiều ngược lại, tỉ lệ các mẫu có $x_1 = 1$ cho thấy số đếm được chia thành hai phần như thế nào, và ta tiếp tục với phần lớn hơn. M. R. Jerrum, L. G. Valiant và V. V. Vazirani đã làm cho ý này chính xác đối với mọi bài toán mà các chứng chỉ có thể được chọn từng bit một, sao cho phần còn lại là một bài toán cùng loại [@jerrumvaliantvazirani1986]. Đối với các bài toán này, có một sơ đồ xấp xỉ ngẫu nhiên thời gian đa thức đầy đủ khi và chỉ khi có một máy lấy các chứng chỉ với phân phối gần đều. Phân phối của máy được phép sai khác phân phối đều không quá $\varepsilon$, và thời gian chạy của máy là đa thức theo $|x|$ và $\log \frac{1}{\varepsilon}$. Chúng tôi phát biểu điều này mà không chứng minh.

::: theorem thm:shrp-permanent-scheme (Jerrum, Sinclair và Vigoda) {lean="none: chỉ phát biểu; một mệnh đề về các máy xác suất"}
Vĩnh thức của một ma trận vuông có phần tử là $0$ và $1$ có một sơ đồ xấp xỉ ngẫu nhiên thời gian đa thức đầy đủ. Điều tương tự đúng với các ma trận có phần tử là các số nguyên không âm viết trong hệ nhị phân.
:::

Chúng tôi không chứng minh định lý này [@jerrumsinclairvigoda2004]. Các mẫu được lấy từ một xích Markov trên các cặp ghép của một đồ thị hai phía.

::: pitfall pit:shrp-scheme-hardness (Đầy đủ nhưng dễ xấp xỉ)
Vĩnh thức của một ma trận có phần tử là $0$ và $1$ là $\mathrm{\#P}$-đầy đủ và có một sơ đồ xấp xỉ. Hàm $\mathrm{\#SAT}$ cũng là $\mathrm{\#P}$-đầy đủ, và không có sơ đồ nào trừ khi $\mathrm{NP} = \mathrm{RP}$. Đây không phải là một mâu thuẫn. Phép quy dẫn về vĩnh thức lấy số dư của câu trả lời theo một môđun lớn, và một sai số tương đối, dù nhỏ, cũng làm hỏng số dư này.
:::

Đối với các cặp ghép hoàn hảo của mọi đơn đồ thị hữu hạn, dù là hai phía hay không, một bản thảo ngày 23 tháng 9 năm 2026 tuyên bố có một sơ đồ như vậy [@openai2026ar]. Bản thảo này chưa qua phản biện, và không có gì trong cuốn sách này dựa vào bản thảo đó.

::: check chk:shrp-sampling
1. Một công thức ở dạng chuẩn tuyển có hai số hạng $x_1$ và $x_2$, và $n = 2$. Các số $|U|$, $s$, $2^L$ và xác suất của một lần trúng bằng bao nhiêu?
2. Chứng minh của @thm:shrp-karp-luby hỏng ở chỗ nào nếu ta tính mọi cặp của $U$ là lần trúng?
3. Sơ đồ của @thm:shrp-karp-luby có dẫn đến một sơ đồ cho $\mathrm{\#SAT}$ của một CNF $\varphi$ hay không, nếu ta lấy $2^n$ trừ đi số đếm của $\neg \varphi$?
:::
