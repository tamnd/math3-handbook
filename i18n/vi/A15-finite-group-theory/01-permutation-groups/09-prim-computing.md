---
title: "Nhận ra các nhóm khổng lồ"
source: content/A15-finite-group-theory/01-permutation-groups/09-prim-computing.md
source_hash: "61eb2eb1"
translator: agent
reviewed_by: ""
---

Hãy đưa cho máy tính hai hoán vị của 1000 điểm. Chúng có sinh ra $A_{1000}$ hoặc $S_{1000}$ không? Các nhóm $A_n$ và $S_n$ được gọi là *các nhóm khổng lồ*. Một chuỗi ổn định hóa trả lời được câu hỏi này, nhưng các quỹ đạo của nó có tới 1000 điểm ở mỗi tầng trong khoảng 1000 tầng. Có một cách nhanh hơn nhiều. Định lý Jordan nói rằng chỉ cần một phần tử có dạng thích hợp là đủ để chứng minh câu trả lời. Và trong $A_n$ và $S_n$, những phần tử như vậy không hiếm.

## Các chu trình nguyên tố dài

::: lemma lem:prim-long-cycle (Một chu trình nguyên tố dài) {lean="none: được kiểm tra bằng các phép kiểm thử Go"}
Cho $G$ là một nhóm hoán vị bắc cầu bậc $n$, và cho $g \in G$ có một chu trình có độ dài nguyên tố $p$ với $p > n/2$. Khi đó $G$ nguyên thủy, và một lũy thừa của $g$ là một chu trình có độ dài $p$. Nếu thêm $p \le n - 3$, thì $G \ge A_n$.
:::

::: proof
Mọi chu trình khác của $g$ gộp lại có $n - p < p$ điểm, nên độ dài của chúng nhỏ hơn $p$. Gọi $e$ là bội chung nhỏ nhất của các độ dài này. Khi đó $p$ không chia hết $e$, nên $c = g^e$ là một chu trình có độ dài $p$ và giữ cố định mọi điểm khác.

Giả sử $G$ có một hệ khối gồm $k$ khối có cỡ $b$, với $k, b \ge 2$. Khi đó $kb = n$, nên $k \le n/2 < p$ và $b \le n/2 < p$. Hoán vị mà $c$ cảm sinh trên $k$ khối có cấp 1 hoặc $p$. Một hoán vị của ít hơn $p$ điểm không thể có cấp $p$, nên $c$ giữ cố định mọi khối. Vì cùng lý do, $c$ giữ cố định mọi điểm của mỗi khối. Nhưng $c \ne 1$. Vậy $G$ nguyên thủy. Khẳng định cuối cùng là @thm:prim-jordan-prime.
:::

Một hoán vị ngẫu nhiên có một chu trình như vậy thường xuyên đến mức nào?

::: proposition prop:prim-giant (Tỉ lệ của các chu trình nguyên tố dài) {lean="none: được kiểm tra bằng các phép kiểm thử Go"}
Cho $n/2 < p \le n - 2$ với $p$ là một số nguyên tố. Tỉ lệ các hoán vị có một chu trình độ dài $p$ đúng bằng $1/p$, trong $S_n$ và cả trong $A_n$.
:::

::: proof
Một hoán vị không thể có hai chu trình độ dài $p$, vì $2p > n$. Vậy hãy chọn $p$ điểm của chu trình, một trong $(p - 1)!$ chu trình trên các điểm đó, và một hoán vị bất kỳ của $n - p$ điểm còn lại. Số hoán vị có một chu trình như vậy là
$$
\binom{n}{p} (p - 1)! \, (n - p)! = \frac{n!}{p} .
$$
Có ít nhất hai điểm còn lại. Với mỗi cách chọn $p$ điểm, cố định hai điểm $u$ và $v$ trong số các điểm còn lại. Phép nhân với $(u\ v)$ thay đổi hoán vị của $n - p$ điểm còn lại và đổi chỗ các hoán vị chẵn và các hoán vị lẻ trong tập đang xét. Vậy một nửa số hoán vị ấy là chẵn, và đó đúng là tỉ lệ $1/p$ của $A_n$.
:::

Với hai số nguyên tố khác nhau lớn hơn $n/2$, hai biến cố loại trừ nhau. Vậy tỉ lệ $\beta(n)$ của các phần tử có một chu trình độ dài nguyên tố $p$ với $n/2 < p \le n - 3$ là tổng của $1/p$ trên các số nguyên tố này. Những số nguyên tố như thế tồn tại với mọi $n \ge 8$. Điều này được suy ra từ định đề Bertrand, do Chebyshev chứng minh: với mỗi số nguyên $m > 3$ có một số nguyên tố $p$ với $m < p < 2m - 2$. Hãy lấy $m = \lfloor n/2 \rfloor$. @fig:prim-giant và bảng sau cho thấy độ lớn của $\beta(n)$.

| $n$ | các số nguyên tố $p$ với $n/2 < p \le n - 3$ | $\beta(n)$ | $\log 2 / \log n$ | số lần thử khi $\varepsilon = 1/1000$ |
| --- | --- | --- | --- | --- |
| 8 | 5 | 0.2000 | 0.3333 | 35 |
| 12 | 7 | 0.1429 | 0.2789 | 49 |
| 20 | 11, 13, 17 | 0.2267 | 0.2314 | 31 |
| 100 | 10 số nguyên tố từ 53 đến 97 | 0.1412 | 0.1505 | 49 |
| 1000 | 73 số nguyên tố từ 503 đến 997 | 0.1014 | 0.1003 | 69 |
| 10000 | 560 số nguyên tố từ 5003 đến 9973 | 0.0779 | 0.0753 | 89 |

Cột $\log 2/\log n$ là giá trị mà định lý số nguyên tố dự đoán khi $n$ lớn. Ngay cả với 10000 điểm, cứ 13 phần tử thì có một phần tử dùng được.

::: figure fig:prim-giant {fig=a15-prim-giant width=0.9}
Tỉ lệ $\beta(n)$ của các phần tử của $S_n$ hoặc $A_n$ có một chu trình độ dài nguyên tố $p$ với $n/2 < p \le n - 3$, cho $8 \le n \le 200$. Các điểm nhảy khi một số nguyên tố đi vào hoặc ra khỏi khoảng. Đường cong nét đứt là $\log 2/\log n$. Tỉ lệ luôn lớn hơn 0.09 trong cả hình.
:::

## Phép kiểm tra

::: algorithm alg:prim-giant (Một phép kiểm tra ngẫu nhiên cho nhóm thay phiên và nhóm đối xứng) {lean="none: được kiểm tra bằng các phép kiểm thử Go"}
Đầu vào: một nhóm hoán vị bắc cầu $G$ bậc $n \ge 8$, một nguồn các phần tử ngẫu nhiên của $G$, và một số $\varepsilon > 0$. Đầu ra: "có, $G \ge A_n$", hoặc "có lẽ không".

1. Tính $\beta(n)$, tổng của $1/p$ trên các số nguyên tố với $n/2 < p \le n - 3$. Gọi $t$ là số nguyên nhỏ nhất với $t \ge \log(1/\varepsilon)/\beta(n)$.
2. Lấy một phần tử ngẫu nhiên $g$ của $G$ và tìm độ dài các chu trình của nó. Nếu một trong các độ dài là một số nguyên tố $p$ với $n/2 < p \le n - 3$, dừng lại với câu trả lời "có".
3. Lặp lại bước 2 cho đến khi đã thử $t$ phần tử. Khi đó dừng lại với câu trả lời "có lẽ không".
:::

Câu trả lời "có" là một chứng minh, theo @lem:prim-long-cycle. Câu trả lời "có lẽ không" có thể sai. Nếu $G \ge A_n$ và các phần tử được chọn độc lập và có phân phối đều, thì mỗi lần thử thất bại với xác suất $1 - \beta(n) \le e^{-\beta(n)}$. Vậy câu trả lời sai có xác suất nhiều nhất $e^{-t\beta(n)} \le \varepsilon$. Sai lầm chỉ xảy ra ở một phía. Chi phí nhỏ, vì mỗi lần thử chỉ đọc một hoán vị.

```go file=examples/A15/permgroup/giant.go region=giant
for t := Trials(n, eps); t > 0; t-- {
    if LongCycle(random()) > 0 {
        return true // by the theorem of Jordan
    }
}
return false
```

Với nhóm của hai cách tráo, $n = 12$ và $p = 7$ là số nguyên tố duy nhất trong khoảng. Cấp 95040 không phải là bội của 7, nên phép kiểm tra không bao giờ trả lời "có". Chương trình của ta cần 49 lần thử để trả lời "có lẽ không" với $\varepsilon = 1/1000$. Với hai hoán vị ngẫu nhiên của 1000 điểm, câu trả lời "có" đến sau khoảng mười lần thử.

Các phần tử ngẫu nhiên lấy từ đâu? Một chuỗi ổn định hóa cho ta chúng, nhưng chuỗi chính là thứ mà phép kiểm tra muốn tránh. Trong thực hành, người ta giữ một danh sách ngắn các phần tử của $G$, rồi nhân một phần tử ngẫu nhiên của danh sách với một phần tử khác, lặp đi lặp lại. Với phương pháp này, cận $\varepsilon$ dựa trên kinh nghiệm chứ không dựa trên một chứng minh [@seress2003, Chapter 2].

Hai hoán vị ngẫu nhiên có thường sinh ra một nhóm khổng lồ không? Dixon chứng minh rằng xác suất đó tiến tới 1 [@dixon1969]. Trở ngại chính là một điểm bất động chung: nó có xác suất khoảng $1/n$. @exr:prim-random-pairs yêu cầu bạn đếm với $n = 12$.

## Có bao nhiêu nhóm nguyên thủy?

Mỗi bậc $n \ge 3$ có các nhóm nguyên thủy $A_n$ và $S_n$. Bảng sau đếm các nhóm nguyên thủy bậc $n$, sai khác một phép liên hợp trong $S_n$, kể cả $A_n$ và $S_n$.

| $n$ | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| số nhóm | 1 | 2 | 2 | 5 | 4 | 7 | 7 | 11 | 9 | 8 | 6 |

Các số này lấy từ bách khoa toàn thư trực tuyến về các dãy số nguyên [@oeisa000019]. Mọi nhóm nguyên thủy có bậc nhỏ hơn 4096 được liệt kê trong [@coutts2011], và các công trình sau này còn đi xa hơn. Với hầu hết các bậc chỉ có hai nhóm, theo một định lý của Cameron, Neumann và Teague có dùng định lý phân loại [@cameron1982]. Bốn nhóm bậc 6 là $A_6$, $S_6$, $\mathrm{PGL}_2(5)$ và nhóm con chỉ số 2 của nó.

Một trong những cận lâu đời nhất cho các nhóm còn lại là cận sau.

*Định lý Bochert.* Cho $G$ là một nhóm nguyên thủy bậc $n$ không chứa $A_n$. Khi đó $|S_n : G| \ge \lfloor (n + 1)/2 \rfloor!$ [@bochert1889].

@exr:prim-bochert chứng minh nó từ @thm:prim-jordan-three. Với $n = 6$, cận này nói rằng chỉ số ít nhất là 6, và $\mathrm{PGL}_2(5)$ có đúng chỉ số này. Với $n = 12$, cận là $6! = 720$, và nhóm của hai cách tráo có chỉ số $5040$. Với $n$ lớn, cận này yếu. Maróti chứng minh kết quả sau bằng định lý phân loại các nhóm đơn hữu hạn, và ta không dùng nó. Nếu $G$ nguyên thủy bậc $n$, thì

$$
|G| \le n \prod_{i = 0}^{\lfloor \log_2 n \rfloor - 1} (n - 2^i) < n^{1 + \lfloor \log_2 n \rfloor} ,
$$ {#eq:prim-maroti}

với hai loại ngoại lệ [@maroti2002]. Loại thứ nhất gồm các nhóm nằm giữa $(A_m)^r$ và $S_m \wr S_r$ tác động lên các dãy gồm $r$ tập con của $\{1, \dots, m\}$, mỗi tập con có $k$ phần tử. Với $r = k = 1$, chúng chính là các nhóm khổng lồ. Loại thứ hai có bốn nhóm 4-bắc cầu, với các bậc 11, 12, 23 và 24. Nhóm bậc 12 là nhóm của hai cách tráo. Cận khi $n = 12$ là $12 \cdot 11 \cdot 10 \cdot 8 = 10560$, và $95040$ lớn gấp chín lần cận đó.

Điều này trả lời câu hỏi mở đầu ở dạng tổng quát. Một nhóm bắc cầu trên mười hai lá bài hoặc giữ nguyên một cách chia các lá bài, hoặc chứa mọi hoán vị chẵn, hoặc là một trong bốn nhóm nhỏ, sai khác cách đặt tên các lá bài. Nhóm của hai cách tráo là nhóm lớn nhất trong bốn nhóm này.

::: check chk:prim-computing
1. Một nhóm bắc cầu bậc 20 chứa một phần tử có kiểu chu trình $13 \cdot 4 \cdot 2 \cdot 1$. Bạn biết gì về nhóm này? Nếu kiểu là $13 \cdot 6 \cdot 1$ thì sao?
2. Tính $\beta(9)$ và số lần thử khi $\varepsilon = 1/100$.
3. Phép kiểm tra trả lời "có lẽ không" cho một nhóm $G$ bậc 30. Những khẳng định nào đã được chứng minh?
:::
