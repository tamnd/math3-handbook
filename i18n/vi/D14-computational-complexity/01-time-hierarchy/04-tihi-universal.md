---
title: "Phép mô phỏng phổ dụng trên hai băng"
source: content/D14-computational-complexity/01-time-hierarchy/04-tihi-universal.md
source_hash: "1b42a40f"
translator: agent
reviewed_by: ""
---

Một máy phổ dụng có một số băng cố định, nhưng nó phải chạy được các máy có số băng tùy ý. Ta cũng muốn các đầu đọc của nó dịch chuyển theo một cách đã biết trước.

::: definition def:tihi-oblivious (Máy lãng quên) {lean="none: Mathlib chưa có những máy như vậy"}
Một [[oblivious-turing-machine|**máy Turing có đầu đọc không phụ thuộc đầu vào**]], gọi ngắn gọn là máy lãng quên (oblivious), là một máy mà số bước chỉ phụ thuộc vào độ dài $n$ của đầu vào, và vị trí của các đầu đọc sau $s$ bước chỉ phụ thuộc vào $n$ và $s$.
:::

Vậy ta biết trước bước nào đọc cái mà một bước trước đó đã viết. Chương 2 và Chương 6 dùng điều này.

## Cách đơn giản

Cho $T$ là một hàm dựng được theo thời gian, và giả sử $M$ quyết định $A$ trong không quá $b = c \, T(n)$ bước. Một máy lãng quên đặt mọi băng của $M$ lên một băng làm việc có nhiều *rãnh*: một ô chứa một ký hiệu cho mỗi băng của $M$, và các dấu cho những đầu đọc đang ở đó. Với mỗi bước của $M$, một lần quét qua các ô $-b, \dots, b$ rồi quay về gom các ký hiệu ở chỗ các dấu. Lần quét thứ hai viết các ký hiệu mới và dời các dấu. Các lần quét tiếp tục cho tới khi đủ $b$ bước, kể cả khi $M$ dừng sớm hơn. Tất cả tốn $O(T(n)^2)$ bước. Máy tính $T(n)$ trước tiên, và khi tính, nó đọc mỗi chữ cái của $x$ như là $1$. @fig:tihi-oblivious cho thấy kết quả.

::: figure fig:tihi-oblivious {fig=d14-tihi-oblivious width=0.95}
Đầu đọc của một băng làm việc theo thời gian. Bên trái là một máy dịch sang phải với mỗi chữ số $0$ và sang trái với mỗi chữ số $1$ của đầu vào, trên $00110101$ và $11100010$. Bên phải là phép mô phỏng lãng quên đơn giản của chín bước của máy đó, với $b = 9$. Đường đi của phép mô phỏng là như nhau với mọi đầu vào có độ dài $8$.
:::

Phần lớn quãng đường đi là lãng phí, vì một bước của $M$ chỉ thay đổi một ô của mỗi băng.

## Các vùng

F. C. Hennie và R. E. Stearns tìm ra một cách tốt hơn vào năm 1966 [@henniestearns1966]. Đầu đọc ở lại gần ô $0$, còn nội dung của các băng thì dịch chuyển. Băng có chỗ trống ở nhiều nơi, nên phần lớn các lần dịch chuyển đều ngắn.

Giả sử $M$ có $k$ băng làm việc. Cùng với băng đầu vào, có $K = k + 1$ băng, và ta đặt chúng lên $K$ rãnh của băng làm việc thứ nhất của máy mới $Z$. Ô $0$ chứa $K$ ký hiệu dưới các đầu đọc của $M$. Ở mỗi phía của ô này có các *vùng* $0, 1, 2, \dots$ Vùng $i$ gồm sáu *khối*, mỗi khối có $2^i$ ô. Ở phía phải, vùng này chiếm các ô từ $6(2^i - 1) + 1$ tới $6(2^{i+1} - 1)$, và phía trái là ảnh đối xứng gương. Trên mỗi rãnh, một khối có thể *đầy*, khi đó mỗi ô của khối chứa một ký hiệu của $M$, hoặc khối đó *rỗng*. Lúc đầu, ba khối của mỗi vùng là đầy.

Gọi $l_i$ và $r_i$ là số khối đầy của một rãnh trong vùng trái $i$ và trong vùng phải $i$. Phép mô phỏng giữ hai tính chất.

1. Các khối đầy của một vùng là những khối gần ô $0$ nhất, và $l_i + r_i = 6$.
2. Các khối đầy và ô $0$, đọc từ trái sang phải và bỏ qua các khối rỗng, là một đoạn liền của băng của $M$, với đầu đọc của $M$ ở ô $0$.

Số $e_i = l_i - 3 = 3 - r_i$ là *độ dư* của vùng $i$. Lúc đầu số này bằng $0$.

Phép mô phỏng diễn ra theo các vòng $t = 1, 2, 3, \dots$, mỗi vòng cho một bước của $M$. Gọi $\nu(t)$ là số $\nu$ lớn nhất sao cho $2^\nu$ chia hết $t$.

::: algorithm alg:tihi-zones (Vòng $t$ của phép mô phỏng với các vùng)
1. *Bước.* Đọc $K$ ký hiệu trong ô $0$, tra trong bảng của $M$ xem $M$ làm gì, và viết các ký hiệu mới vào ô đó.
2. *Dịch.* Trên mỗi rãnh mà đầu đọc sang phải, đặt ký hiệu của ô $0$ vào trước vùng trái $0$. Sau đó lấy ký hiệu đầu tiên của vùng phải $0$ đưa vào ô $0$. Vậy $e_0$ tăng $1$. Nếu đầu đọc sang trái, làm đối xứng gương, và $e_0$ giảm $1$.
3. *Nhớ.* Với $i = 0, 1, \dots, \nu(t) - 1$, làm như sau trên mỗi rãnh. Nếu $e_i \geq 2$, lấy hai khối đầy ngoài cùng của vùng trái $i$ và biến chúng thành khối trong cùng của vùng trái $i + 1$. Lấy khối trong cùng của vùng phải $i + 1$ và biến nó thành hai khối đầy ngoài cùng của vùng phải $i$. Vậy $e_i$ giảm $2$ và $e_{i+1}$ tăng $1$. Nếu $e_i \leq -2$, làm đối xứng gương. Trong các trường hợp còn lại, không thay đổi gì.
:::

Khi $M$ đã dừng, các vòng vẫn tiếp tục mà không có bước và không có lần dịch nào. Hai khối ngoài cùng của vùng $i$ chứa số ký hiệu bằng một khối của vùng $i + 1$, và chúng nằm cạnh nhau trên băng của $M$. Vì vậy Tính chất 2 vẫn đúng. @fig:tihi-zones cho thấy một vòng có hai phép nhớ.

::: figure fig:tihi-zones {fig=d14-tihi-zones width=1.0}
Một rãnh trong một lần chạy mà đầu đọc của $M$ sang phải ở mỗi bước. Các khối đầy được tô màu. Phía trên là sau vòng $3$: vùng trái $0$ và vùng trái $1$ đều có bốn khối đầy. Phía dưới là sau vòng $4$: hai khối được đánh dấu của vùng trái $1$ đã trở thành một khối của vùng $2$. Ở bên phải, một khối của vùng $2$ đã trở thành hai khối của vùng $1$.
:::

Vì sao luôn có chỗ cho các khối mới? Vùng $i$ chỉ thay đổi trong những vòng mà $2^i$ chia hết, và cứ hai vòng như vậy thì có một vòng vùng này có thể bỏ bớt độ dư.

::: lemma lem:tihi-excess (Luôn có chỗ) {lean="none: Mathlib chưa có phép mô phỏng như vậy"}
Trên mỗi rãnh, sau mỗi vòng $t$ và với mỗi $i$, ta có $|e_i| \leq 2$. Nếu $2^{i+1}$ chia hết $t$, thì ta còn có $|e_i| \leq 1$. Mỗi khối mà một phép nhớ cần lấy đều đầy, và mỗi khối mà nó lấp vào đều rỗng.
:::

::: proof
Số $e_0$ thay đổi không quá $1$ trong một lần dịch. Với $i \geq 1$, số $e_i$ thay đổi không quá $1$ trong bước nhớ của $i - 1$, bước này chỉ xảy ra nếu $2^i$ chia hết $t$. Ngoài ra, $e_i$ chỉ thay đổi trong bước nhớ của $i$, bước này chỉ xảy ra nếu $2^{i+1}$ chia hết $t$, và khi đó $|e_i|$ nhỏ đi.

Cố định $i$ và giả sử $|e_i| \leq 1$ sau một vòng $s$ mà $2^{i+1}$ chia hết. Điều này đúng với $s = 0$. Trong vòng $s + 2^i$, độ dư thay đổi không quá $1$, nên khi đó $|e_i| \leq 2$. Trong vòng $s + 2^{i+1}$, độ dư lại thay đổi không quá $1$, nên có lúc ta chỉ có $|e_i| \leq 3$. Nhưng bước nhớ của $i$ theo ngay sau đó, và nó biến $\pm 2$ thành $0$ và biến $\pm 3$ thành $\pm 1$. Trong mọi vòng khác cho tới vòng $s + 2^{i+1}$, số $e_i$ không thay đổi. Theo quy nạp, hai cận đúng với mọi vòng.

Do tính đối xứng, ta xét một bước nhớ của $i$ với $e_i \geq 2$. Ta có $l_i \geq 5$ và $r_i \leq 1$. Vậy vùng trái $i$ có hai khối đầy ngoài cùng, và vùng phải $i$ có chỗ cho hai khối nữa. Trước bước này $|e_{i+1}| \leq 2$, vì vùng $i + 1$ chưa thay đổi trong vòng này. Vậy vùng trái $i + 1$ có chỗ cho một khối, và vùng phải $i + 1$ có một khối đầy.

Lần dịch cũng có chỗ. Trước lần dịch $|e_0| \leq 2$, nên mỗi vùng trong hai vùng $0$ có ít nhất một khối đầy và ít nhất một khối rỗng.
:::

Vậy vùng $i$ thay đổi nhiều nhất một lần trong $2^i$ vòng, và mỗi lần tốn $O(2^i)$ bước, vì các vùng $0, \dots, i$ chiếm $O(2^i)$ ô. Trong mỗi hàng của thời gian biểu ở @fig:tihi-zone-times, công việc trung bình cho mỗi vòng bị chặn, và $s$ vòng có khoảng $\log s$ hàng.

::: figure fig:tihi-zone-times {fig=d14-tihi-zone-times width=0.95}
Thời gian biểu cho các vòng từ $1$ tới $64$. Một chấm ở hàng $i$ có nghĩa là vùng $i$ có thể thay đổi trong vòng này. Cỡ của chấm cho thấy cỡ của một khối. Các hàng $0, 1, \dots, 6$ có $64, 32, 16, 8, 4, 2, 1$ chấm.
:::

::: example ex:tihi-zones (Một nghìn lần dịch theo một hướng, và đi qua đi lại)
Ta đếm các ký hiệu trên một rãnh. Nếu vùng $v$ là vùng cuối cùng thay đổi trong một vòng, thì có $2^v$ ký hiệu đi vào hoặc đi ra khỏi vùng này ở bên trái, và ở bên phải cũng vậy. Ta tính $2 \cdot 2^v$ cho vòng này.

*Một hướng.* Đầu đọc của $M$ sang phải trong cả $1024$ vòng. Khi đó mỗi độ dư được nhớ sang vùng sau ngay khi thời gian biểu cho phép, và vùng cuối cùng thay đổi trong vòng $t$ là vùng $\nu(t)$. Với $v \leq 9$, đó là vùng $v$ trong $2^{9-v}$ vòng: vùng $0$ trong $512$ vòng, và vùng $5$ trong $16$ vòng. Trong vòng $1024$ đó là vùng $10$. Mỗi số trong mười số $v \leq 9$ cho $2^{9-v} \cdot 2 \cdot 2^v = 1024$ ký hiệu, và vòng cuối cùng cho $2048$. Tổng là $12\,288 = 1.2 \cdot 1024 \cdot \log 1024$.

*Đi qua đi lại.* Đầu đọc luân phiên sang phải và sang trái. Khi đó $e_0$ lần lượt là $1, 0, 1, 0, \dots$ và không có phép nhớ nào. Mỗi vòng dời $2$ ký hiệu, tổng cộng $2048$.
:::

Gói `examples/D14/zones` thực hiện phép mô phỏng cho một rãnh, so sánh nó với một băng thường sau mỗi vòng, và đếm cả hai số của ví dụ. Trong đoạn chương trình, `z.Left[i]` chứa các ký hiệu trong các khối đầy của vùng trái $i$, và ký hiệu gần ô $0$ nhất đứng đầu. Hàm `TrailingZeros` cho $\nu(t)$.

```go file=examples/D14/zones/zones.go region=tape
// Move does one round: the head moves by d, which is -1, 0 or 1, and then come the carries.
func (z *Tape) Move(d int) {
    z.Round++
    last := -1
    switch d {
    case 1:
        z.Left[0], last = append([]byte{z.Center}, z.Left[0]...), 0
        z.Center, z.Right[0] = z.Right[0][0], z.Right[0][1:]
    case -1:
        z.Right[0], last = append([]byte{z.Center}, z.Right[0]...), 0
        z.Center, z.Left[0] = z.Left[0][0], z.Left[0][1:]
    }
    for i := range bits.TrailingZeros(uint(z.Round)) {
        if i+1 == len(z.Left) {
            z.grow()
        }
        if z.carry(i) {
            last = i + 1
        }
    }
    if last >= 0 {
        z.Last[last]++
        z.Moved += 2 << last
    }
}
```

## Các đầu đọc

Các đầu đọc của $Z$ phải tìm ra các vùng và dịch chuyển như nhau với mọi đầu vào. Băng làm việc thứ hai giúp cả hai việc này.

::: lemma lem:tihi-zones (Mô phỏng với các vùng) {lean="none: Mathlib chưa có phép mô phỏng như vậy"}
Có một hằng số $c$ sao cho với mỗi máy $M$ có một máy $Z$ có hai băng làm việc thực hiện @alg:tihi-zones cho $M$ trong các vòng $1, 2, 3, \dots$ không bao giờ kết thúc. Sau vòng $s$, trạng thái của $Z$ giữ trạng thái của $M$ sau $s$ bước, hoặc câu trả lời của $M$ nếu $M$ đã dừng. Với mỗi $s \geq 1$, $s$ vòng đầu tiên mất không quá $c \, s (1 + \log s)$ bước, và vị trí của các đầu đọc của $Z$ sau một số bước cho trước chỉ phụ thuộc vào số bước này và vào $n$.
:::

::: proof
*Trên các băng có gì.* Băng làm việc thứ nhất có $K$ rãnh với các vùng. Băng thứ hai có cùng số rãnh, dành cho các bản sao. Cả hai băng có dấu ở ô $0$ và ở ô đầu tiên của mỗi vùng, của mỗi khối, và của nửa thứ hai của mỗi khối. Một rãnh nữa của băng thứ nhất chứa các chữ số nhị phân của số vòng: chữ số $i$ nằm trong ô đầu tiên của vùng phải $i$.

*Thời gian biểu.* Để đếm vòng, $Z$ xem các chữ số $0, 1, 2, \dots$ theo thứ tự này. Chừng nào chữ số $i$ còn là $1$, máy viết $0$, thực hiện bước nhớ của $i$, rồi đi tiếp tới $i + 1$. Khi gặp $0$, máy viết $1$, và vòng kết thúc. Các chữ số trước vòng $t$ là các chữ số của $t - 1$, tận cùng bằng một chữ số không và $\nu(t)$ chữ số một. Vậy các bước nhớ là đúng những bước với $i < \nu(t)$.

*Tới vùng trái và quay về.* Khi $Z$ đã đọc chữ số $i$, cả hai đầu đọc ở trên ô đầu tiên của vùng phải $i$. Để tìm vùng trái $i$, đầu đọc thứ hai quay về ô $0$. Sau đó đầu đọc thứ nhất đi tới ô $0$ trong khi đầu đọc thứ hai đi sang trái. Tại chỗ dừng lại, đầu đọc thứ hai đặt một dấu, và đây là ô đầu tiên của vùng trái $i$. Nó trở về ô $0$, rồi cả hai đầu đọc cùng đi tới dấu đó và xóa dấu. Đường về cũng như vậy, với hai phía đổi chỗ. Vậy khi bước nhớ kết thúc, cả hai đầu đọc lại ở trên ô đầu tiên của vùng phải $i$, và chúng đi tiếp tới vùng $i + 1$. Việc này mất $O(2^i)$ bước, và cách dịch chuyển chỉ phụ thuộc vào $i$.

*Một bước nhớ.* Cắt đôi các khối của vùng $i + 1$. Khi đó các vùng $i$ và $i + 1$ có $6 + 12 = 18$ mảnh, mỗi mảnh $2^i$ ô, ở mỗi phía. Máy chạy một lượt qua các mảnh này, chép chúng vào cùng các ô đó của băng thứ hai, và ghi vào trạng thái của nó những mảnh nào đầy trên rãnh nào. Sau đó máy đi qua mọi cặp $(a, b)$ các mảnh ở cùng một phía, theo một thứ tự cố định. Đầu đọc thứ hai chạy qua mảnh $a$ trong khi đầu đọc thứ nhất chạy qua mảnh $b$. Trên những rãnh mà nội dung mới của $b$ là nội dung cũ của $a$, máy chép. Ở những chỗ $b$ trở thành rỗng, máy viết dấu rỗng. Các đầu đọc chạy những lượt như nhau, dù các rãnh cần gì. Có $2 \cdot 18^2$ cặp, và mọi mảnh đều cách ô $0$ không quá $24 \cdot 2^i$ ô. Vậy một bước nhớ của $i$ mất không quá $c' \, 2^i$ bước, và cách dịch chuyển của nó chỉ phụ thuộc vào $i$.

*Các vùng mới.* Lúc đầu chỉ có vùng $0$. Lần đầu tiên cần tới vùng $v \geq 1$ là trong bước nhớ của $v - 1$ ở vòng $2^v$, và khi đó $Z$ dựng vùng này ở cả hai phía. Một khối của vùng mới dài bằng hai khối của vùng $v - 1$, nên đầu đọc thứ hai chạy qua hai khối cũ trong khi đầu đọc thứ nhất đánh dấu một khối mới. Sau đó $Z$ lấp đầy ba khối ở mỗi phía. Tới lúc này các đầu đọc của $M$ đã dịch không quá $2^v$ lần, và các vùng cũ chứa $3(2^v - 1) \geq 2^v$ ô ở mỗi phía của điểm xuất phát. Vậy chưa đầu đọc nào của $M$ tới các ô tiếp theo. Các ô này trống, trừ $3 \cdot 2^v$ ô tiếp theo ở phía phải của băng đầu vào. Đầu đọc trên băng đầu vào của $Z$ bây giờ đọc những ô này, và nó dừng ở ô trống đứng sau đầu vào. Các ô $0$ và $n + 1$ của băng đầu vào được đánh dấu, nên $Z$ biết khi nào một bước dịch của đầu đọc trên băng đầu vào của $M$ không có tác dụng. Một vùng mới $v$ tốn không quá $c' \, 2^v$ bước.

*Phép đếm.* Bước, lần dịch và đường về ô $0$ có cùng các cận. Vậy vòng $t$ mất không quá $c'' \, 2^{\nu(t)}$ bước. Trong các số $1, \dots, s$ có không quá $s / 2^i$ bội của $2^i$, nên
$$ \sum_{t=1}^s 2^{\nu(t)} \leq \sum_{0 \leq i \leq \log s} 2^i \cdot \frac{s}{2^i} \leq s \, (1 + \log s) . $$ {#eq:tihi-zone-sum}
Đầu đọc trên băng đầu vào chỉ dịch khi một vùng được dựng, và nó dừng ở ô $n + 1$. Vậy các vị trí chỉ phụ thuộc vào $n$ và vào số bước.
:::

Máy $Z$ không bao giờ dừng. Để dừng máy này ở một thời điểm không phụ thuộc vào đầu vào, ta cần một đồng hồ, và do đó cần một cận dựng được.

::: theorem thm:tihi-hennie-stearns (Hennie và Stearns) {lean="none: Mathlib chưa có phép mô phỏng như vậy"}
Cho $T$ là một hàm dựng được theo thời gian và cho $M$ là một máy với số băng làm việc tùy ý quyết định $A$ trong thời gian $c_0 \, T$, với một hằng số $c_0$. Khi đó có một máy lãng quên với hai băng làm việc quyết định $A$ trong thời gian $O(T(n) \log T(n))$.
:::

::: proof
*Giai đoạn 1: thời điểm dừng.* Cho $C$ là một máy tính $\operatorname{bin}(T(n))$ trong $O(T(n))$ bước. Chạy máy $Z$ của @lem:tihi-zones cho $C$, với băng đầu ra của $C$ là một băng nữa, và đọc mỗi chữ cái của đầu vào như là $1$. Khi $C$ dừng, $\ell = \ell(T(n))$ chữ số của $T(n)$ nằm trong các vùng của một rãnh. Đầu đọc thứ nhất quét một lần qua các vùng. Với mỗi chữ số, đầu đọc thứ hai viết một ký hiệu $1$ lên một rãnh riêng và dịch một ô ra xa ô $0$. Nó viết thêm $a$ ký hiệu $1$ nữa, trong đó $a$ là một hằng số với $2^a \geq c_0$. Vậy băng thứ hai chứa từ $1^{\ell + a}$ cạnh ô $0$. Máy xóa mọi thứ khác và đưa mọi đầu đọc trở về. Theo bổ đề, Giai đoạn 1 mất $O(T(n) \log T(n))$ bước.

*Giai đoạn 2: phép mô phỏng.* Chạy $Z$ cho $M$ trên $x$. Mỗi khi một vùng mới được dựng, một dấu dời đi một ô dọc theo từ $1^{\ell + a}$, và việc này mất $O(v)$ bước với vùng $v$. Khi tới lúc phải dựng vùng $\ell + a$, máy dừng với câu trả lời của $M$. Điều này xảy ra ở vòng $2^{\ell + a}$. Vậy đã có $2^{\ell + a} - 1 \geq 2^a (2^\ell - 1) \geq c_0 \, T(n)$ vòng hoàn thành. Tới lúc đó $M$ đã dừng, và trạng thái của $Z$ giữ câu trả lời. Vì $2^\ell \leq 2 \, T(n)$, có $O(T(n))$ vòng, và Giai đoạn 2 mất $O(T(n) \log T(n))$ bước.

Cách dịch chuyển trong Giai đoạn 1 và số $\ell$ chỉ phụ thuộc vào $n$. Cùng với @lem:tihi-zones, toàn bộ máy này là một máy lãng quên.
:::

Tính dựng được chỉ được dùng trong Giai đoạn 1. Chương 2 cần biết nhiều hơn về cách dịch chuyển.

::: corollary cor:tihi-timetable (Thời gian biểu tính được) {lean="none: Mathlib chưa có phép mô phỏng như vậy"}
Với máy $Z$ của @lem:tihi-zones, có một thuật toán tính vị trí của mọi đầu đọc sau $s$ bước từ cách viết nhị phân của $n$ và $s$, trong thời gian đa thức theo $\log(n + 2) + \log(s + 1)$. Điều này cũng đúng với Giai đoạn 2 của @thm:tihi-hennie-stearns nếu $\ell$ được cho trước.
:::

::: proof
Một vòng $t$ gồm một số cố định các lượt chạy của các đầu đọc cho mỗi $i \leq \nu(t)$. Mỗi lượt đi từ một đầu của một mảnh tới một đầu khác, và mọi đầu mảnh là các số $a \, 2^i + b$ với $a$ và $b$ thuộc một danh sách hữu hạn. Trong Giai đoạn 2, mỗi vòng $t = 2^v$ còn có một số cố định các lượt chạy cho dấu trên từ $1^{\ell + a}$, và độ dài của chúng cho bởi công thức tường minh theo $v$. Vậy độ dài của vòng $t$ là một số tường minh phụ thuộc vào $\nu(t)$ và vào việc $t$ có là một lũy thừa của $2$ hay không. Trong $t$ vòng đầu tiên có $\lfloor t / 2^i \rfloor - \lfloor t / 2^{i+1} \rfloor$ vòng với $\nu = i$. Vậy tổng độ dài của $t$ vòng đầu tiên là một tổng tường minh có $O(\log t)$ số hạng. Tìm vòng chứa bước $s$ bằng cách chia đôi một khoảng, rồi tìm lượt chạy trong vòng này, rồi tìm các vị trí. Vị trí của đầu đọc trên băng đầu vào cũng tường minh theo cách như vậy.
:::

Chứng minh của @lem:tihi-zones không hề dùng việc bước tiếp theo của $M$ là duy nhất. Vì vậy $Z$ cũng mô phỏng được một máy có hai hàm chuyển, với cùng lựa chọn như $M$ trong mỗi vòng. Chương 2 dùng điều này.

## Máy phổ dụng

Bây giờ một máy có thể chạy mọi máy.

::: corollary cor:tihi-universal (Một máy phổ dụng có đồng hồ) {lean="none: Mathlib chưa có máy phổ dụng với một cận thời gian"}
Có một máy $U$ với bốn băng làm việc và một hằng số $c$ có tính chất sau. Với mỗi mô tả $u$ có một hằng số $c_u$ dùng chung cho mọi mã $\alpha = u10^j$ và mọi từ $x$. Nếu $M_\alpha$ dừng trên $x$ sau $t$ bước, thì $U$ dừng trên $\langle \alpha, x \rangle$ với cùng câu trả lời, và với cùng đầu ra nếu $M_\alpha$ có băng đầu ra, sau không quá
$$ c \, |\alpha| + c_u (1 + t \log t) $$ {#eq:tihi-universal-cost}
bước. Nếu $M_\alpha$ không dừng trên $x$, thì $U$ không dừng trên $\langle \alpha, x \rangle$.

Nếu $g$ dựng được theo thời gian, có một máy chạy $U$ trong không quá $g(N)$ bước trên mỗi đầu vào có độ dài $N$ và bác bỏ nếu $U$ chưa dừng. Máy này chạy trong thời gian $O(g(N))$.
:::

::: proof
Máy $U$ đọc $\alpha$ và chép mô tả $u$ sang băng làm việc thứ ba. Nếu $\alpha$ không có dạng $u10^j$ với một mô tả $u$, máy bác bỏ. Tất cả mất $O(|\alpha|)$ bước, và thêm một hằng số phụ thuộc vào $u$ để kiểm tra $u$. Lúc này đầu đọc của băng đầu vào ở chỗ bắt đầu của $x$.

Bây giờ $U$ làm những gì máy $Z$ cho $M_\alpha$ làm. Nó viết các trạng thái và các ký hiệu của $Z$ dưới dạng các từ. Một ô của $Z$ trở thành một bản ghi gồm $B$ ô trên băng làm việc thứ nhất hoặc thứ hai, trong đó $B$ chỉ phụ thuộc vào $u$. Trạng thái của $M_\alpha$, các ký hiệu dưới các đầu đọc của nó, và danh sách các mảnh đầy của một bước nhớ là các từ trên băng thứ ba, cạnh $u$. Băng thứ tư chứa từ $1^B$ để đo các bản ghi, và các bộ đếm nhỏ. Với một bước của $Z$, máy $U$ đọc và viết một số cố định các bản ghi, dịch đi một bản ghi, và đi dọc băng thứ ba. Thời gian cho việc này chỉ phụ thuộc vào $u$. Một băng đầu ra của $M_\alpha$ là một băng được mô phỏng nữa. Khi $M_\alpha$ đã dừng, $U$ đi một lần qua các vùng và chép đầu ra sang băng đầu ra của chính nó, trong $O(t)$ bước với $u$ cố định. Cùng với @lem:tihi-zones, ta được @eq:tihi-universal-cost. Đầu đọc của băng đầu vào dịch chuyển như của $Z$, bên trong từ $x$.

Khẳng định cuối cùng là @lem:tihi-clock cho máy $U$.
:::

Hằng số $c_u$ không tăng khi ta thêm các chữ số không vào mã. Lập luận đường chéo dựa vào điều này.

::: check chk:tihi-universal
1. Trong lần chạy theo một hướng, $e_0$, $e_1$, $e_2$ bằng bao nhiêu sau các vòng $5$, $6$, $7$, $8$?
2. Các vùng từ $0$ tới $4$ có tất cả bao nhiêu ô, tính cả hai phía?
3. Những phần nào của chứng minh của @thm:tihi-hennie-stearns hỏng nếu $T$ không dựng được? Máy $Z$ vẫn làm được gì?
:::
