---
title: "Va chạm"
source: content/C9-cryptography/04-hash-functions/03-hmsg-collisions.md
source_hash: "72ae63be"
translator: agent
reviewed_by: ""
---

Các mã xác thực của Mục 4.2 cần một khối của trường cho mỗi khối của thông điệp, và một mã xác thực từ một hàm giả ngẫu nhiên xử lý một khối ngắn. Các thông điệp dài cần một công cụ biến trước một văn bản có độ dài bất kỳ thành một giá trị ngắn. Một hàm băm làm việc này, và hàm băm là công khai: ai cũng có thể tính được. Sau đó một mã xác thực, hoặc một chữ ký trong Chương 8, làm việc trên giá trị ngắn. Điều này chỉ an toàn nếu không ai có thể tìm ra hai văn bản có cùng một giá trị, vì khi đó một thẻ cho văn bản này sẽ là một thẻ cho văn bản kia.

Những cặp như vậy luôn tồn tại. Một hàm từ mọi văn bản vào các xâu 256 bit ánh xạ vô hạn văn bản vào một tập hữu hạn, nên theo nguyên lý chuồng bồ câu, có hai văn bản có cùng một giá trị (@exr:hmsg-lean). Vậy độ an toàn không thể có nghĩa là không có cặp nào như vậy. Độ an toàn phải có nghĩa là không thuật toán hiệu quả nào tìm ra được một cặp như vậy.

Với một hàm cố định, điều này khó phát biểu. Một cặp có cùng giá trị tồn tại, nên thuật toán in ra cặp này cũng tồn tại, và thuật toán đó chạy nhanh, ngay cả khi không ai biết đó là thuật toán nào. Vì vậy định nghĩa tiệm cận dùng một họ hàm với một khóa được lấy ngẫu nhiên rồi đưa cho kẻ tấn công. Khóa này là công khai, khác với khóa của một mã xác thực: khóa chỉ dùng để chọn hàm.

::: definition def:hmsg-collision-resistant (Tính kháng va chạm)
Một hàm băm là một cặp thuật toán hiệu quả $(\mathrm{Gen}, H)$ cùng với một đa thức $\ell$. Với đầu vào $1^\lambda$, thuật toán $\mathrm{Gen}$ cho ra một khóa $s$. Sau đó $H$ nhận $s$ và một xâu $x \in \{0,1\}^*$ và cho ra $H^s(x) \in \{0,1\}^{\ell(\lambda)}$. Trong trò chơi va chạm, người thách đấu lấy $s \leftarrow \mathrm{Gen}(1^\lambda)$ và đưa $s$ cho kẻ tấn công $\mathcal{A}$, và kẻ tấn công cho ra hai xâu $x$ và $x'$. Kẻ tấn công thắng nếu $x \ne x'$ và $H^s(x) = H^s(x')$; một cặp như vậy là một va chạm. Hàm băm có **tính kháng va chạm** nếu mọi kẻ tấn công hiệu quả đều thắng với xác suất không đáng kể. Khi đó ta cũng gọi hàm băm này là một hàm băm kháng va chạm.
:::

Các hàm đang được dùng, chẳng hạn SHA-256, không có khóa và có đầu ra cố định 256 bit. Với các hàm này, khẳng định là cụ thể: cho đến nay chưa ai công bố một va chạm, và phương pháp tốt nhất đã biết cần khoảng $2^{128}$ lần tính giá trị, là chi phí của tấn công tổng quát ở dưới. Katz và Lindell trình bày chi tiết định nghĩa có khóa và quan hệ của định nghĩa này với các hàm thực tế [@katzlindell2020, Chương 6].

Hai tính chất yếu hơn cũng được dùng. Trong trò chơi nghịch ảnh thứ hai, kẻ tấn công nhận $s$ và một $x$ phân phối đều gồm $n$ bit, và phải tìm $x' \ne x$ với $H^s(x') = H^s(x)$. Trong trò chơi nghịch ảnh, kẻ tấn công nhận $s$ và $y = H^s(x)$ với một $x$ phân phối đều gồm $n$ bit, và phải tìm một $x'$ bất kỳ với $H^s(x') = y$. Một nghịch ảnh thứ hai cho một va chạm, nên tính kháng va chạm cho ngay tính kháng nghịch ảnh thứ hai.

Tính kháng va chạm cũng cho tính kháng nghịch ảnh khi hàm thu nhỏ đầu vào đủ nhiều, chẳng hạn $n \ge \ell + \lambda$. Hãy chạy một thuật toán tìm nghịch ảnh trên $y = H^s(x)$. Câu trả lời $x'$ của thuật toán chỉ phụ thuộc vào $y$, và khi biết $y$, đầu vào $x$ có phân phối đều trên tập $H^{-1}(y)$ gồm các đầu vào $n$ bit có giá trị $y$. Vậy $x' = x$ với xác suất không vượt quá
$$ \sum_{y} \Pr[H^s(x) = y] \cdot \frac{1}{\lvert H^{-1}(y) \rvert} = \sum_{y} \frac{\lvert H^{-1}(y) \rvert}{2^n} \cdot \frac{1}{\lvert H^{-1}(y) \rvert} \le \frac{2^{\ell}}{2^{n}} \le 2^{-\lambda} , $$
trong đó tổng lấy trên các giá trị $y$ có xuất hiện. Mỗi lần thuật toán tìm nghịch ảnh thành công với $x' \ne x$ cho va chạm $(x, x')$. Không tính chất nào trong hai tính chất này có nghĩa là giá trị che giấu đầu vào. @exr:hmsg-half-input đưa ra một hàm kháng va chạm có giá trị để lộ một nửa đầu vào.

Mỗi tính chất trong ba tính chất đều bị phá bởi một tấn công tổng quát, là tấn công có hiệu lực với mọi hàm và dùng hàm như một hộp đen. Để tìm một nghịch ảnh của một giá trị $\ell$ bit, hãy thử các đầu vào cho đến khi có một đầu vào cho đúng $y$; mỗi lần thử thành công với xác suất khoảng $2^{-\ell}$, nên việc này cần khoảng $2^{\ell}$ lần thử. Một va chạm rẻ hơn nhiều.

## Tấn công ngày sinh

Hãy băm các đầu vào khác nhau $x_1, x_2, \ldots$ và giữ các cặp $(H^s(x_i), x_i)$ trong một bảng được sắp theo giá trị, cho đến khi một giá trị xuất hiện lần thứ hai. Phép tìm kiếm này là **tấn công ngày sinh**. Nếu hàm hoạt động như một hàm ngẫu nhiên thì các giá trị của hàm trên các đầu vào khác nhau là độc lập và có phân phối đều, và bài toán ngày sinh của D1 cho số lần thử.

::: proposition prop:hmsg-birthday-attack (Tấn công ngày sinh)
Cho $y_1, y_2, \ldots$ độc lập và có phân phối đều trên một tập gồm $N$ phần tử, và gọi $T$ là số $n$ nhỏ nhất sao cho $y_n$ bằng một $y_i$ đứng trước. Khi đó với mọi $n \ge 0$,
$$ \Pr[T \le n] \ge 1 - e^{-n(n-1)/(2N)} \quad \text{and} \quad \Pr[T \le n] \le \frac{n(n-1)}{2N} , $$ {#eq:hmsg-birthday}
và số lần thử trung bình là $\mathrm{E}[T] \le \sqrt{\pi N / 2} + 2$.
:::

::: proof
Biến cố $T > n$ nói rằng $y_1, \ldots, y_n$ đôi một khác nhau. Theo @prop:birthday, biến cố này có xác suất $q_n \le e^{-n(n-1)/(2N)}$, và điều này cho cận thứ nhất. Biến cố $T \le n$ nói rằng có một cặp trong $y_1, \ldots, y_n$ bằng nhau. Xác suất của biến cố này không vượt quá kỳ vọng của số cặp bằng nhau, và theo cùng mệnh đề đó, kỳ vọng này là $\binom{n}{2} / N$. Điều này cho cận thứ hai.

Với trung bình, hãy dùng $\mathrm{E}[T] = \sum_{n \ge 0} \Pr[T > n]$, đẳng thức đúng với mọi biến ngẫu nhiên nhận giá trị nguyên dương. Ở đây $q_0 = q_1 = 1$, và $n(n-1) \ge (n-1)^2$ cho $q_n \le e^{-(n-1)^2/(2N)}$ với $n \ge 1$. Với $j = n - 1$,
$$ \mathrm{E}[T] \le 1 + \sum_{j \ge 0} e^{-j^2/(2N)} \le 1 + 1 + \int_0^\infty e^{-u^2/(2N)}\, du = 2 + \sqrt{\pi N / 2} , $$
vì các số hạng với $j \ge 1$ không vượt quá tích phân của hàm giảm $e^{-u^2/(2N)}$ trên $[j - 1, j]$.
:::

Một phép tính tinh hơn cho $\mathrm{E}[T] = \sqrt{\pi N / 2} + 2/3 + O(N^{-1/2})$ [@flajolet2009, Ví dụ II.10]. Vậy trung bình tấn công cần khoảng $\sqrt{\pi/2}\,\sqrt{N} \approx 1.2533 \sqrt{N}$ lần thử, và theo cận thứ nhất của @eq:hmsg-birthday, tấn công thành công với xác suất ít nhất là $1/2$ sau $\sqrt{2 \ln 2}\,\sqrt{N} + 1 \approx 1.1774 \sqrt{N} + 1$ lần thử. Cận thứ hai nói rằng ít lần thử hơn thì không giúp được bao nhiêu: $2^{\ell/2 - 10}$ lần thử tìm ra một va chạm của một hàm ngẫu nhiên $\ell$ bit với xác suất nhỏ hơn $2^{-21}$.

Với 32 bit, $N = 2^{32}$ và $\sqrt{\pi N / 2} = 82137.2$. Trung bình chính xác $\sum_n q_n$ là $82137.86$, và xác suất của một va chạm vượt qua $1/2$ tại $77164$ lần thử. @fig:hmsg-birthday cho thấy toàn bộ đường cong. Với SHA-256, tấn công cần khoảng $1.25 \cdot 2^{128}$ lần tính giá trị, một khối lượng mà không ai thực hiện được.

::: figure fig:hmsg-birthday {fig=c9-hmsg-birthday width=0.9}
Xác suất của một va chạm trong $n$ giá trị phân phối đều gồm 32 bit. Xác suất này vượt qua $1/2$ tại $n = 77164$, và số lần thử trung bình là $82138$. Đường nét đứt là cận trên $n(n-1)/(2N)$ của @eq:hmsg-birthday.
:::

Mệnh đề giả thiết các giá trị có phân phối đều. Một hàm thực tế có thể cho một số giá trị thường xuyên hơn các giá trị khác, nhưng điều này chỉ làm va chạm đến sớm hơn. Gọi $p_y$ là xác suất của giá trị $y$. Với một cặp lần thử, xác suất để hai giá trị bằng nhau là $\sum_y p_y^2$. Theo bất đẳng thức Cauchy và Schwarz, xác suất này ít nhất là $1/N$, và dấu bằng xảy ra đúng khi các giá trị có phân phối đều.

::: pitfall pit:hmsg-half-bits (Một nửa số bit)
Một giá trị băm $\ell$ bit chỉ kháng va chạm đến khoảng $2^{\ell/2}$ bước, không phải $2^{\ell}$. Một hàm 128 bit, chẳng hạn MD5, cho nhiều nhất là 64 bit an toàn trước va chạm, ngay cả khi hàm không có điểm yếu riêng nào. Và $2^{64}$ lần tính giá trị nằm trong tầm với ngày nay: va chạm của SHA-1 trong Mục 4.5 đã tốn khoảng $2^{63}$ [@stevens2017]. Đó là lý do các hàm cho những hệ thống mới có đầu ra từ 256 bit trở lên. @exr:hmsg-birthday-160 tính các con số cho 160 bit.
:::

## Va chạm với ít bộ nhớ

Bảng của tấn công ngày sinh chứa khoảng $\sqrt{N}$ mục. Với một hàm băm 160 bit, $N = 2^{160}$, tấn công thực hiện khoảng $2^{80}$ lần tính giá trị và lưu khoảng $2^{80}$ mục. Nhiều máy có thể chia nhau các lần tính giá trị, nhưng không ai có nhiều bộ nhớ đến thế. Phương pháp rho của Pollard, mà T1 dùng để phân tích số ra thừa số (@alg:prt-pollard-rho), tìm ra một va chạm mà chỉ lưu hai giá trị.

Hãy chỉ xét hàm băm trên các đầu vào $\ell$ bit, để hàm trở thành một ánh xạ $f$ từ một tập hữu hạn vào chính tập đó, và theo dõi dãy $x_{i+1} = f(x_i)$ từ một điểm bắt đầu $x_0$. Vì tập là hữu hạn, có một giá trị lặp lại. Gọi $x_t$ là giá trị đầu tiên xuất hiện lại, với $x_{t+c} = x_t$ cho $c \ge 1$ nhỏ nhất. Khi đó $x_0, \ldots, x_{t-1}$ là một đuôi và $x_t, \ldots, x_{t+c-1}$ là một chu trình, và hình vẽ của dãy trông giống chữ cái Hy Lạp $\rho$ (@fig:hmsg-rho). Nếu $t \ge 1$ thì điểm $x_t$ có hai điểm đứng trước khác nhau: $x_{t-1}$ trên đuôi và $x_{t+c-1}$ trên chu trình. Hai điểm này tạo thành một va chạm, vì $f(x_{t-1}) = x_t = x_{t+c} = f(x_{t+c-1})$.

::: figure fig:hmsg-rho {fig=c9-hmsg-rho width=0.95}
Dãy $x_{i+1} = f(x_i)$ của ánh xạ $f$ biến $x$ thành 12 bit đầu tiên của SHA-256 của ba chữ số thập lục phân của $x$, bắt đầu từ $x_0 = \mathtt{000}$. Đuôi có 34 điểm và chu trình có 7 điểm. Điểm cuối của đuôi, $x_{33} = \mathtt{b56}$, và điểm cuối của chu trình, $x_{40} = \mathtt{5b1}$, cùng đi đến $x_{34} = \mathtt{497}$.
:::

Ý tưởng của Floyd tìm một chỉ số $i$ với $x_i = x_{2i}$ và chỉ lưu hai giá trị (@prop:prt-rho-birthday). Vì $x_i = x_{2i}$, điểm $x_i$ nằm trên chu trình và $c$ chia hết $i$, nên $i \ge t$ và $x_a = x_{a+i}$ với mọi $a \ge t$. Với $a < t$, hai điểm khác nhau, vì $x_a$ nằm trên đuôi còn $x_{a+i}$ nằm trên chu trình. Một lượt đi thứ hai dùng điều này để đến được điểm nơi đuôi gặp chu trình.

::: algorithm alg:hmsg-rho-collision (Phương pháp rho tìm một va chạm)
1. đầu vào: một ánh xạ $f$ từ một tập hữu hạn vào chính tập đó và một điểm bắt đầu $x_0$; đặt $x = f(x_0)$ và $y = f(f(x_0))$
2. khi $x \ne y$: thay $x$ bằng $f(x)$ và $y$ bằng $f(f(y))$
3. đặt $x = x_0$
4. khi $f(x) \ne f(y)$: thay $x$ bằng $f(x)$ và $y$ bằng $f(y)$
5. trả về va chạm $(x, y)$ nếu $x \ne y$, nếu không thì trả về “thất bại”, và khi đó thử một điểm bắt đầu khác
:::

Khi kết thúc bước 2, $x = x_i$ và $y = x_{2i}$ với một chỉ số $i$ như trên. Trong bước 4, $x = x_j$ và $y = x_{j+i}$, nên vòng lặp dừng tại $j$ đầu tiên có $x_{j+1} = x_{j+1+i}$, tức là $j + 1 = t$ khi $t \ge 1$. Khi đó $x = x_{t-1}$ nằm trên đuôi và $y = x_{t-1+i}$ nằm trên chu trình, hai điểm này khác nhau, và cả hai đều đi đến $x_t$. Nếu $t = 0$ thì điểm bắt đầu nằm trên chu trình, vòng lặp dừng ngay với $x = y = x_0$, và phương pháp thất bại. Bước 2 thực hiện $i \le t + c$ vòng, mỗi vòng ba lần tính $f$, và bước 4 thực hiện $t$ vòng, mỗi vòng hai lần tính. Với một ánh xạ ngẫu nhiên, $t + c$ là số giá trị khác nhau trước lần lặp lại đầu tiên, tức là $T - 1$ theo cách nói của @prop:hmsg-birthday-attack, nên trung bình phương pháp thực hiện nhiều nhất là khoảng $5 \cdot 1.25 \sqrt{N}$ lần tính giá trị. Phương pháp cần thời gian gấp vài lần thời gian của tấn công ngày sinh và hầu như không cần bộ nhớ.

```go file=examples/C9/hashing/rho.go region=rho-collision
// RhoCollision looks for a collision of a map f of a finite set to itself by
// the rho method from the start x0, and it stores two values only. It returns
// two different inputs with the same value, or false when x0 lies on a cycle.
func RhoCollision(f func(uint64) uint64, x0 uint64) (uint64, uint64, bool) {
    x, y := f(x0), f(f(x0))
    for x != y { // x = x_i and y = x_2i
        x, y = f(x), f(f(y))
    }
    x = x0 // from now on x = x_j and y = x_(j+i)
    for {
        fx, fy := f(x), f(y)
        if fx == fy {
            return x, y, x != y
        }
        x, y = fx, fy
    }
}
```

::: example ex:hmsg-rho-sha256 (Một va chạm của 32 bit của SHA-256)
Gọi $f(x)$ là 32 bit đầu tiên của SHA-256 của tám chữ số thập lục phân viết thường của $x$, một ánh xạ từ tập các từ 32 bit vào chính tập đó. Từ $x_0 = \mathtt{00000000}$, dãy có một đuôi gồm $t = 8368$ điểm và một chu trình gồm $c = 18781$ điểm. Lượt đi của Floyd trong bước 2 gặp nhau tại $i = 18781$, bội nhỏ nhất của $c$ không nhỏ hơn $t$. Sau đó bước 4 chạy $8368$ vòng và trả về
$$ x = \mathtt{6b7690d5}, \qquad y = \mathtt{7dab59cd} . $$
Thật vậy, SHA-256 của văn bản `6b7690d5` bắt đầu bằng `933d034c1dfcc935`, và SHA-256 của `7dab59cd` bắt đầu bằng `933d034cd55c9047`: 32 bit đầu tiên trùng nhau. Phép tìm kiếm đã thực hiện $3 \cdot 18781 + 2 \cdot 8368 = 73079$ lần tính SHA-256 và lưu hai từ. Điểm bắt đầu này là may mắn, vì trung bình của $t + c$ là khoảng $82137$. Tấn công ngày sinh trên cùng hàm này lưu khoảng $82000$ từ.
:::

Cùng phương pháp này sẽ tìm ra một va chạm của SHA-256 đầy đủ sau khoảng $2^{131}$ lần tính giá trị, nên thứ bảo vệ hàm không phải là bộ nhớ, mà là thời gian. Các phép tìm kiếm va chạm thực tế cho những hàm băm ngắn chạy các biến thể của phương pháp rho trên nhiều bộ xử lý cùng lúc. Các đa va chạm của @exr:hmsg-multicollision lặp lại tấn công ngày sinh, và @exr:hmsg-compute yêu cầu tìm va chạm 32 bit đầu tiên bằng một bảng.

::: check chk:hmsg-collisions
1. Trung bình, tấn công ngày sinh cần khoảng bao nhiêu lần tính giá trị cho một hàm băm 64 bit, và việc tìm một nghịch ảnh cần khoảng bao nhiêu lần?
2. Vì sao @alg:hmsg-rho-collision thất bại khi điểm bắt đầu $x_0$ nằm trên chu trình?
3. Hãy chỉ ra rằng một hàm băm có độ dài đầu ra $\ell(\lambda) = \lceil 2 \log_2 \lambda \rceil$ không bao giờ kháng va chạm.
:::
