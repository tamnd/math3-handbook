---
title: "Hàm giả ngẫu nhiên"
source: content/C9-cryptography/02-pseudorandomness/06-owfn-functions.md
source_hash: "9ee3ba34"
translator: agent
reviewed_by: ""
---

Một dãy đệm dài có thứ tự: muốn tới bit số $2^{40}$ của @fig:owfn-stretch, bạn phải tính mọi bit đứng trước nó. Hai người dùng chung một khóa sẽ muốn có một cái bảng mà cả hai đều mở được ở trang bất kỳ. Một cái bảng có một xâu ngẫu nhiên 128 bit cho mỗi $x \in \{0, 1\}^{128}$ gồm $2^{135}$ bit, nên không ai lưu được nó. Một khóa 128 bit có thể thay cho một cái bảng như vậy không?

Lần thử đầu tiên là $F_k(x) = k \oplus x$. Mỗi giá trị riêng lẻ đều phân phối đều. Nhưng một kẻ tấn công xin hai giá trị sẽ tính được $F_k(x) \oplus F_k(x') = x \oplus x'$, và khóa mất. Vậy định nghĩa phải cho kẻ tấn công được hỏi.

::: definition def:owfn-prf (Hàm giả ngẫu nhiên)
Cho $n$ và $m$ là các đa thức nhận giá trị nguyên dương. Một hàm có khóa là một thuật toán chạy trong thời gian đa thức, tính $F_k(x) \in \{0, 1\}^{m(\lambda)}$ từ một khóa $k \in \{0, 1\}^\lambda$ và $x \in \{0, 1\}^{n(\lambda)}$. Kẻ tấn công $\mathcal{D}$ biết thuật toán $F$ và nhận $1^\lambda$. Nó gửi các truy vấn $x$ do nó chọn, lần lượt từng cái một, và mỗi truy vấn có thể phụ thuộc vào các câu trả lời trước đó. Người thách đấu trả lời trong một trong hai thế giới.

- Nó rút $k \leftarrow \{0, 1\}^\lambda$ một lần lúc bắt đầu và trả lời mỗi $x$ bằng $F_k(x)$.
- Nó rút $R$ một cách đều từ tập mọi hàm $\{0, 1\}^{n(\lambda)} \to \{0, 1\}^{m(\lambda)}$ và trả lời mỗi $x$ bằng $R(x)$.

$\mathcal{D}$ chỉ thấy các câu trả lời. Cuối cùng nó trả về một bit, và
$$ \mathrm{Adv}(\mathcal{D}) = \bigl\lvert \Pr[\mathcal{D}^{F_k}(1^\lambda) = 1] - \Pr[\mathcal{D}^{R}(1^\lambda) = 1] \bigr\rvert . $$ {#eq:owfn-prf}
$F$ là một **hàm giả ngẫu nhiên** nếu lợi thế này không đáng kể với mỗi $\mathcal{D}$ hiệu quả.
:::

Ký hiệu $\mathcal{D}^{O}$ có nghĩa là các truy vấn của $\mathcal{D}$ được $O$ trả lời. Một hàm ngẫu nhiên $R$ quá dài để rút một lần, nhưng không cần làm vậy. Rút một xâu phân phối đều mới cho mỗi truy vấn mới, và lặp lại câu trả lời cũ cho một truy vấn cũ. Các câu trả lời có cùng phân phối. Một bộ phân biệt lặp lại một truy vấn không học được gì từ nó, nên từ đây ta giả thiết rằng mọi truy vấn đều khác nhau.

Một bộ sinh cho ra một hàm như vậy bằng cách nào? Cho $G$ nhân đôi đầu vào của nó: $G(s) = G_0(s) \,\|\, G_1(s)$ với hai nửa, mỗi nửa gồm $\lambda$ bit. Theo @prop:owfn-stretch, một bộ sinh như vậy tồn tại nếu có một bộ sinh an toàn nào đó với một bit thêm. Một lần dùng $G$ làm ra hai khóa từ một khóa. Lặp lại việc này trên các khóa mới, và sau $n$ vòng có $2^n$ khóa. Chúng là các lá của một cây nhị phân có khóa ở gốc, gọi là **cây GGM**, theo tên của Goldreich, Goldwasser và Micali. Muốn tìm một lá, bạn chỉ cần đường đi tới nó, như @fig:owfn-ggm cho thấy.

::: algorithm alg:owfn-ggm (Một lá của cây)
Đầu vào: một khóa $k \in \{0, 1\}^\lambda$ và $x = x_1 \cdots x_n \in \{0, 1\}^n$.

1. $s \gets k$
2. với $i = 1, \ldots, n$: $s \gets G_{x_i}(s)$
3. trả về $F_k(x) = s$
:::

::: figure fig:owfn-ggm {fig=c9-owfn-ggm width=0.92}
Cây của một hàm trên ba bit. Bộ sinh đồ chơi gửi một byte tới hai byte, viết bằng các chữ số thập lục phân. Khóa là $\mathtt{2a}$, và đường đi của $x = 101$ đi sang phải, sang trái, sang phải và kết thúc tại $F_k(101) = \mathtt{39}$.
:::

::: example ex:owfn-ggm (Ba bit)
Trong @fig:owfn-ggm, khóa $\mathtt{2a}$ có các con $\mathtt{68}$ và $\mathtt{48}$. Đầu vào $101$ đi tới $\mathtt{48}$, rồi tới con trái $\mathtt{44}$ của nó, rồi tới con phải $\mathtt{39}$ của nút đó. Việc này cần 3 lần gọi bộ sinh. Cả bảng có 8 giá trị và cần 7 lần gọi. Với $n = 128$, một giá trị tốn 128 lần gọi, và cái bảng không bao giờ được viết ra.
:::

```go file=examples/C9/prng/prng.go region=ggm
// Double is a model of a generator: 32 bytes in, 64 bytes out.
func Double(s [32]byte) (left, right [32]byte) {
    left = sha256.Sum256(append([]byte{0}, s[:]...))
    right = sha256.Sum256(append([]byte{1}, s[:]...))
    return left, right
}

// GGM walks down the tree from the root k: left for a bit 0 of x and
// right for a bit 1. All words x of one key must have the same length.
func GGM(k [32]byte, x []int) [32]byte {
    for _, b := range x {
        left, right := Double(k)
        if k = left; b == 1 {
            k = right
        }
    }
    return k
}
```

Chương trình dùng SHA-256 làm mô hình của một bộ sinh. Chưa ai chứng minh được rằng nó là một bộ sinh.

::: theorem thm:owfn-ggm (Goldreich, Goldwasser và Micali)
Cho $G$ là một bộ sinh giả ngẫu nhiên an toàn với độ giãn $2\lambda$, và cho $n$ là một đa thức nhận giá trị nguyên dương. Khi đó hàm $F$ của @alg:owfn-ggm, với các khóa và các giá trị gồm $\lambda$ bit và các đầu vào gồm $n(\lambda)$ bit, là một hàm giả ngẫu nhiên.

Ở dạng chính xác: cho $\mathcal{D}$ là một kẻ tấn công trong trò chơi của @def:owfn-prf, hỏi nhiều nhất là $q \ge 1$ truy vấn. Khi đó có một bộ phân biệt $\mathcal{B}$ chống lại $G$ với
$$ \mathrm{Adv}(\mathcal{B}) = \frac{\mathrm{Adv}(\mathcal{D})}{q\,n} . $$ {#eq:owfn-ggm}
Nó chạy $\mathcal{D}$ một lần và chạy $G$ nhiều nhất là $qn$ lần, và nó rút nhiều nhất là $2q + 1$ xâu gồm $\lambda$ bit và hai chỉ số ngẫu nhiên.
:::

::: proof
Kế hoạch:

1. thay các nhãn của cây bằng các xâu ngẫu nhiên, từng mức một bắt đầu từ gốc, việc này cho $n$ bước;
2. chia mỗi bước thành $q$ bước nhỏ hơn, một bước cho mỗi nút mà các truy vấn đi tới;
3. để $\mathcal{B}$ chọn ngẫu nhiên một trong $qn$ bước nhỏ.

*Bước 1.* Với $0 \le j \le n$, gọi $K_j$ là thế giới trong đó mọi nút ở độ sâu $j$ có các nhãn phân phối đều và độc lập. Các nhãn bên dưới được suy ra bằng $G$, và một truy vấn $x$ được trả lời bằng nhãn của lá $x$. Trong $K_0$, gốc có một nhãn phân phối đều, đó là khóa, nên $K_0$ là thế giới của $F_k$. Trong $K_n$, mọi lá có các nhãn phân phối đều và độc lập, nên $K_n$ là thế giới của một hàm ngẫu nhiên.

*Bước 2.* Cố định $j$ với $1 \le j \le n$. Một truy vấn $x$ đi qua nút $x_1 \cdots x_{j-1}$ ở độ sâu $j - 1$. Đánh số các nút khác nhau ở độ sâu này theo thứ tự mà các truy vấn đi tới chúng. Có nhiều nhất là $q$ nút như vậy. Với $0 \le t \le q$, gọi $K_{j,t}$ là thế giới sau đây. Các con của $t$ nút đầu tiên nhận các nhãn phân phối đều và độc lập. Các con của mỗi nút về sau nhận hai nửa của $G(s)$ với một $s$ phân phối đều mới. Các nhãn ở độ sâu $j$ được rút khi cần đến, và bên dưới độ sâu $j$ mọi nhãn được suy ra bằng $G$.

Trong $K_{j,0}$, mọi nút xuất hiện ở độ sâu $j - 1$ có các nhãn $s$ phân phối đều và độc lập. Vậy $K_{j,0}$ cho các câu trả lời của $K_{j-1}$. Trong $K_{j,q}$, mọi nhãn ở độ sâu $j$ đều phân phối đều và độc lập, nên nó cho các câu trả lời của $K_j$.

*Bước 3.* $\mathcal{B}$ nhận một xâu $w$ gồm $2\lambda$ bit. Nó rút $J \in \{1, \ldots, n\}$ và $T \in \{1, \ldots, q\}$ một cách đều và độc lập, và chạy $\mathcal{D}$. Nó trả lời các truy vấn như trong thế giới $K_{J,T}$, với một thay đổi: các con của nút số $T$ nhận hai nửa của $w$. Cuối cùng nó trả về bit của $\mathcal{D}$.

Nếu $w$ phân phối đều, $\mathcal{D}$ chơi trong $K_{J,T}$. Nếu $w = G(s)$ với một $s$ phân phối đều, thì nút số $T$ được xử lý như các nút về sau, và $\mathcal{D}$ chơi trong $K_{J,T-1}$. Nếu các truy vấn đi tới ít hơn $T$ nút, $w$ không được dùng và cả hai thế giới cho cùng các câu trả lời. Gọi $\pi(K)$ là xác suất để $\mathcal{D}$ trả về 1 trong thế giới $K$. Trung bình trên $qn$ cách chọn $(J, T)$ là
$$ \frac{1}{qn} \sum_{j=1}^{n} \sum_{t=1}^{q} \bigl( \pi(K_{j,t-1}) - \pi(K_{j,t}) \bigr) = \frac{1}{qn} \sum_{j=1}^{n} \bigl( \pi(K_{j-1}) - \pi(K_j) \bigr) = \frac{\pi(K_0) - \pi(K_n)}{qn} . $$ {#eq:owfn-ggm-sum}
Giá trị tuyệt đối của nó là @eq:owfn-ggm.

*Chi phí.* Với mỗi truy vấn, $\mathcal{B}$ tính một nút ở độ sâu $J - 1$ và đường đi bên dưới nó, nhiều nhất là $n$ lần gọi $G$. Nó rút hai xâu phân phối đều cho mỗi nút trong nhiều nhất là $q$ nút, hoặc một $s$. Nếu $\mathcal{D}$ hiệu quả, thì $q$ không vượt quá một đa thức, $\mathcal{B}$ hiệu quả, và $\mathrm{Adv}(\mathcal{D}) = qn\, \mathrm{Adv}(\mathcal{B})$ là không đáng kể.
:::

Chứng minh không bao giờ viết ra cả cây: chỉ có các nút trên đường đi của $q$ truy vấn là tồn tại. Với $n = 128$ và $q = 2^{32}$, độ hao hụt là $2^{39}$. Một bộ sinh có lợi thế không quá $2^{-80}$ trong thời gian cho trước để lại cận $2^{-41}$.

::: pitfall pit:owfn-prefix (Mọi đầu vào cần có cùng độ dài)
Nếu các xâu $x$ được phép có độ dài khác nhau, hàm này bị phá. Giá trị $F_k(x)$ là nhãn của một nút, và với nó thì ai cũng tính được $F_k(x0) = G_0(F_k(x))$ và cả cây bên dưới. Chứng minh dùng một $n$ cố định khi nó nói rằng các truy vấn chỉ được trả lời bằng các lá (@exr:owfn-prefix).
:::

::: check chk:owfn-functions
1. $F_k(x) = k \oplus x$ với $n = m = \lambda$. Kẻ tấn công với hai truy vấn $0^\lambda$ và $1^\lambda$ có lợi thế bao nhiêu?
2. Tính $F_k(011)$ và $F_k(110)$ từ @fig:owfn-ggm.
3. Nếu bạn đi qua cả cây, cần bao nhiêu lần gọi $G$ để có cả $2^n$ giá trị?
:::
