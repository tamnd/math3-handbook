---
title: "Bộ mô phỏng"
source: content/C9-cryptography/09-zero-knowledge/02-zkpf-simulator.md
source_hash: "044eabc8"
translator: agent
reviewed_by: ""
---

Chứng minh của Mục 9.1 không dạy bên kiểm chứng trung thực điều gì, vì Victor biết bit $b$ trước khi Peggy trả lời. Nhưng một bên kiểm chứng phá luật thì có thể biết thêm. Victor có thể gửi một đồ thị $H$ mà anh ta tìm được ở nơi khác, và khi đó Peggy cho anh ta biết $H$ có đẳng cấu với $G_0$ hay không (@exr:zkpf-leak). Vậy một định nghĩa của “không dạy điều gì” phải nói về mọi bên kiểm chứng, trung thực hay không. Mục này đưa ra định nghĩa đó, và một chứng minh tương tác thỏa mãn định nghĩa.

## Chứng minh cho đẳng cấu đồ thị

Đầu vào chung là một cặp đồ thị $G_0, G_1$ có $n$ đỉnh. Bên chứng minh biết một hoán vị $\sigma$ với $G_1 = \sigma(G_0)$. Một vòng có bốn bước.

1. Bên $\mathcal{P}$ rút một hoán vị $\pi$ có phân phối đều và gửi $H = \pi(G_0)$.
2. Bên $\mathcal{V}$ gửi một bit $c$. Bên chứng minh hiểu mọi thông điệp khác 0 là 1.
3. Bên $\mathcal{P}$ gửi $\psi = \pi$ nếu $c = 0$, và gửi $\psi = \pi \circ \sigma^{-1}$ nếu $c = 1$.
4. Bên $\mathcal{V}$ chấp nhận nếu $\psi(G_c) = H$.

Bên chứng minh trung thực luôn qua được, vì $(\pi \circ \sigma^{-1})(G_1) = \pi(G_0) = H$. Nếu các đồ thị không đẳng cấu thì $H$ đẳng cấu với nhiều nhất là một trong hai đồ thị, nên với ít nhất một giá trị của $c$, không câu trả lời nào qua được. Bên kiểm chứng trung thực rút $c$ theo phân phối đều và độc lập với $H$, nên nó chấp nhận với xác suất không vượt quá $1/2$. Với $k$ vòng nối tiếp nhau, sai số đúng đắn là $2^{-k}$, như ở Mục 9.1.

Trong mỗi vòng, bên kiểm chứng thấy $H$, một bản sao có phân phối đều của $G_0$, và một hoán vị đưa $G_0$ hoặc $G_1$ tới bản sao đó. Victor đã có thể tự làm ra một cặp như vậy: rút $\psi$, và đặt $H = \psi(G_c)$. Vấn đề duy nhất là thứ tự. Trong vòng thật, $H$ đến trước và $c$ đến sau, và một Victor gian lận có thể chọn $c$ bằng cách nhìn vào $H$.

## Khung nhìn và bộ mô phỏng

Những gì một bên kiểm chứng có ở cuối một cuộc trao đổi là khung nhìn của nó: đầu vào, các lựa chọn ngẫu nhiên của chính nó và các thông điệp nó nhận được. Mọi thứ nó tính sau đó là một hàm của khung nhìn. Vậy nếu một máy hiệu quả không có nhân chứng làm ra được các khung nhìn có đúng phân phối, thì bên kiểm chứng đã có thể tự chạy máy đó, và cuộc trao đổi không dạy nó điều gì.

::: definition def:zkpf-zero-knowledge (Không tiết lộ tri thức)
Cho $(\mathcal{P}, \mathcal{V})$ là một chứng minh tương tác cho $L$, trong đó $\mathcal{P}$ nhận một nhân chứng $w$ với $(x, w) \in R$. Cho $\mathcal{V}^*$ là một thuật toán hiệu quả bất kỳ đóng vai bên kiểm chứng, với một đầu vào thêm $z$, là lời khuyên của nó. Khung nhìn $\mathrm{View}_{\mathcal{V}^*}(x, w, z)$ là danh sách gồm $x$, $z$, các lựa chọn ngẫu nhiên của $\mathcal{V}^*$ và các thông điệp mà $\mathcal{V}^*$ nhận từ $\mathcal{P}(x, w)$. Một bộ mô phỏng cho $\mathcal{V}^*$ là một thuật toán $\mathcal{S}$ nhận $(x, z)$ và chạy trong thời gian kỳ vọng đa thức theo $\lvert x \rvert$. Chứng minh này là

1. không tiết lộ tri thức hoàn hảo nếu với mọi $\mathcal{V}^*$ hiệu quả, có một bộ mô phỏng $\mathcal{S}$ sao cho, với mọi $(x, w) \in R$ và mọi $z$, đầu ra $\mathcal{S}(x, z)$ và khung nhìn $\mathrm{View}_{\mathcal{V}^*}(x, w, z)$ có cùng phân phối;
2. không tiết lộ tri thức thống kê nếu thay vào đó, khoảng cách biến phân toàn phần giữa hai phân phối không vượt quá $\nu(\lvert x \rvert)$ với một hàm không đáng kể $\nu$;
3. không tiết lộ tri thức tính toán nếu thay vào đó, với mọi bộ phân biệt hiệu quả $\mathcal{D}$, lợi thế $\lvert \Pr[\mathcal{D}(x, w, z, \mathcal{S}(x, z)) = 1] - \Pr[\mathcal{D}(x, w, z, \mathrm{View}_{\mathcal{V}^*}(x, w, z)) = 1] \rvert$ không vượt quá $\nu(\lvert x \rvert)$ với một hàm không đáng kể $\nu$.

Một **chứng minh không tiết lộ tri thức** là một chứng minh tương tác có một trong ba tính chất này.
:::

**Bộ mô phỏng** không nhận nhân chứng, cũng không có cuộc trao đổi nào với bên chứng minh. Bộ mô phỏng có thể chạy $\mathcal{V}^*$ như một chương trình con, lưu trạng thái của nó, và khởi động lại nó từ một trạng thái đã lưu. Một bên kiểm chứng thật không thể làm điều này với bên chứng minh, và bộ mô phỏng có được sức mạnh của mình từ chỉ một khác biệt này. Trong dạng tính toán, bộ phân biệt cũng nhận nhân chứng $w$, nên khung nhìn mô phỏng phải qua được cả một phép thử dùng $w$. Các từ ngữ của @def:secd-indistinguishable vẫn dùng được, với $\lvert x \rvert$ thay cho $\lambda$. Định nghĩa đòi hỏi một bộ mô phỏng cho mỗi bên kiểm chứng. Bên kiểm chứng có thể chạy trong một thời gian đa thức bất kỳ, và bộ mô phỏng có thể chạy lâu hơn, với thời gian lớn gấp một số lần đa thức.

Với chứng minh ở trên, bộ mô phỏng đoán câu thách đấu trước khi làm bản sao. Nếu bên kiểm chứng hỏi đúng bit đã đoán, bộ mô phỏng giữ vòng này. Nếu không đúng, bộ mô phỏng đưa bên kiểm chứng về trạng thái đã lưu và thử lại.

::: algorithm alg:zkpf-isomorphism (Bộ mô phỏng cho chứng minh của đẳng cấu đồ thị)
1. đầu vào: các đồ thị $G_0, G_1$ và một bên kiểm chứng $\mathcal{V}^*$ có một trạng thái đã lưu, trước thông điệp đầu của một vòng
2. lặp lại:
3. $\quad$ rút một bit $c'$ và một hoán vị $\psi$ có phân phối đều, và đặt $H := \psi(G_{c'})$
4. $\quad$ chạy $\mathcal{V}^*$ từ trạng thái đã lưu trên thông điệp $H$, và gọi $c$ là câu trả lời của nó, được hiểu là 0 hoặc 1
5. $\quad$ nếu $c = c'$, trả về các thông điệp $H$ và $\psi$ cùng trạng thái mới của $\mathcal{V}^*$
6. $\quad$ trái lại, bỏ trạng thái mới
:::

Đoạn mã gồm một vòng thật và bộ mô phỏng, với bên kiểm chứng được mô tả bằng một quy tắc đưa $H$ tới $c$.

```go file=examples/C9/zkproofs/iso.go region=isomorphism
// Round runs one round of the proof that G1 = sigma(G0). The prover draws
// pi and sends H = pi(G0). The verifier v picks c. The prover answers psi
// with psi(G_c) = H: psi = pi for c = 0, and pi after sigma^-1 for c = 1.
func Round(g0, g1 Graph, sigma Perm, v Verifier, r *rand.Rand) (View, bool) {
    pi := RandomPerm(g0.N, r)
    h := pi.Apply(g0)
    c := v(h)
    psi := pi
    if c == 1 {
        psi = sigma.Inverse().Then(pi)
    }
    gc := []Graph{g0, g1}[c]
    return view(h, c, psi), psi.Apply(gc) == h
}

// Simulate makes a view without sigma. It guesses the challenge c', draws
// psi and sends H = psi(G_c'), and keeps the try if the verifier asks c'.
// It returns the view and the number of tries.
func Simulate(g0, g1 Graph, v Verifier, r *rand.Rand) (View, int) {
    for tries := 1; ; tries++ {
        c := r.IntN(2)
        psi := RandomPerm(g0.N, r)
        h := psi.Apply([]Graph{g0, g1}[c])
        if v(h) == c {
            return view(h, c, psi), tries
        }
    }
}
```

::: theorem thm:zkpf-graph-isomorphism (Đẳng cấu đồ thị có một chứng minh không tiết lộ tri thức hoàn hảo)
Chứng minh cho đẳng cấu đồ thị với $k$ vòng nối tiếp nhau là một chứng minh tương tác cho tập các cặp đồ thị đẳng cấu, với sai số đúng đắn $2^{-k}$. Chứng minh này không tiết lộ tri thức hoàn hảo. Với một bên kiểm chứng chạy trong thời gian $t$, bộ mô phỏng làm trung bình $2k$ lần thử, và thời gian chạy kỳ vọng của nó là $O(k(t + n^2))$.
:::

::: proof
Tính đầy đủ và tính đúng đắn đã được chỉ ra ở trên. Cố định một bên kiểm chứng hiệu quả $\mathcal{V}^*$ và một lời khuyên $z$. Trước hết, bộ mô phỏng $\mathcal{S}$ rút các lựa chọn ngẫu nhiên $r$ của $\mathcal{V}^*$ như $\mathcal{V}^*$ sẽ rút. Sau đó nó chạy @alg:zkpf-isomorphism cho vòng 1, vòng 2, và cứ thế đến vòng $k$, mỗi lần từ trạng thái mà vòng trước để lại. Cuối cùng nó trả về $x$, $z$, $r$ và các thông điệp $H_1, \psi_1, \ldots, H_k, \psi_k$.

Cả khung nhìn thật và đầu ra của $\mathcal{S}$ đều bắt đầu bằng $x$, $z$ và $r$ có cùng phân phối. Theo quy tắc nhân của xác suất, chỉ cần so sánh từng vòng một. Cố định $r$ và các thông điệp của các vòng trước vòng $i$, và ta chỉ ra rằng $(H_i, \psi_i)$ có cùng phân phối trong khung nhìn thật và trong đầu ra của $\mathcal{S}$. Khi tất cả những thứ này được cố định, câu trả lời của $\mathcal{V}^*$ trong vòng $i$ là một hàm $c = f(H)$ của bản sao $H$, nhận các giá trị 0 và 1. Đặt
$$ T = \{ (h, \psi) : \psi(G_{f(h)}) = h \} . $$
Trong vòng thật, $\pi$ có phân phối đều trên $n!$ hoán vị, và bên chứng minh gửi $h = \pi(G_0)$ cùng $\psi$ của bước 3. Cặp $(h, \psi)$ nằm trong $T$. Ánh xạ từ $\pi$ tới $(h, \psi)$ là một song ánh lên $T$: từ $(h, \psi) \in T$ ta có $\pi = \psi$ nếu $f(h) = 0$ và $\pi = \psi \circ \sigma$ nếu $f(h) = 1$, và hoán vị $\pi$ này đưa $G_0$ tới $h$ vì $G_1 = \sigma(G_0)$. Vậy cặp thật có phân phối đều trên $T$, và $\lvert T \rvert = n!$.

Trong một lần thử, bộ mô phỏng rút $(c', \psi)$ theo phân phối đều trong $2 \cdot n!$ cặp, và nó giữ lần thử này khi và chỉ khi $(\psi(G_{c'}), \psi) \in T$. Mỗi phần tử $(h, \psi)$ của $T$ đến từ đúng một cặp, là cặp có $c' = f(h)$. Vậy một lần thử được giữ với xác suất $n!/(2 \cdot n!) = 1/2$, và cặp được giữ có phân phối đều trên $T$. Đây là phân phối của vòng thật. Số lần thử trong một vòng có phân phối hình học với trung bình 2, nên $k$ vòng cần trung bình $2k$ lần thử. Một lần thử tốn $O(n^2)$ bước cho $\psi$ và $H$, và nhiều nhất là $t$ bước cho lần chạy $\mathcal{V}^*$, và điều này cho cận của thời gian.
:::

Thời gian chạy của bộ mô phỏng chỉ bị giới hạn về mặt kỳ vọng, và không có cận cố định nào cho mọi lần chạy. Nếu nó dừng sau $m$ lần thử trong một vòng và xuất ra “thất bại”, thì nó chạy trong thời gian đa thức theo nghĩa nghiêm ngặt, và đầu ra của nó chỉ khác khung nhìn thật khi một vòng nào đó thất bại. Biến cố này có xác suất không vượt quá $k 2^{-m}$, nên với $m = \lvert x \rvert$, chứng minh là không tiết lộ tri thức thống kê với một cận thời gian nghiêm ngặt. Bộ mô phỏng không phá tính đúng đắn. Bộ mô phỏng chọn được $H$ sau khi biết $c$ chỉ vì nó khởi động lại được $\mathcal{V}^*$, còn trong một cuộc trao đổi thật, $c$ đến sau $H$, và thứ tự này không đổi lại được.

::: example ex:zkpf-house (Một cuộc trao đổi mô phỏng cho ngôi nhà)
Lấy các đồ thị của @fig:zkpf-isomorphism: $G_0$ là ngôi nhà có các cạnh $01, 04, 12, 13, 23, 34$, và $G_1 = \sigma(G_0)$ với $\sigma = (2, 4, 1, 0, 3)$ có các cạnh $01, 03, 04, 14, 23, 24$. Bên kiểm chứng $\mathcal{V}^*$ hỏi $c = 1$ khi và chỉ khi $H$ chứa cạnh $01$. Ngôi nhà có đúng hai tự đẳng cấu, là phép đồng nhất và phép đối xứng $(4, 3, 2, 1, 0)$, nên nó có $5!/2 = 60$ bản sao, và 36 bản sao trong số đó chứa cạnh $01$.

Trong vòng thật của hình, $\pi = (2, 4, 0, 1, 3)$ cho $H$ có các cạnh $01, 04, 13, 14, 23, 24$. Bản sao này chứa $01$, nên $\mathcal{V}^*$ hỏi $c = 1$, và bên chứng minh trả lời $\psi = \pi \circ \sigma^{-1} = (1, 0, 2, 3, 4)$. Bộ mô phỏng không biết $\sigma$. Đây là sáu lần thử đầu của nó, từ một lần chạy của một chương trình giống đoạn mã, cho bốn vòng.

| lần thử | $c'$ | $\psi$ | $H = \psi(G_{c'})$ | $\mathcal{V}^*(H)$ | được giữ |
| --- | --- | --- | --- | --- | --- |
| 1 | 0 | $(3, 0, 2, 4, 1)$ | $02, 03, 04, 13, 14, 24$ | 0 | có, vòng 1 |
| 2 | 0 | $(4, 1, 0, 2, 3)$ | $01, 02, 12, 14, 23, 34$ | 1 | không |
| 3 | 1 | $(1, 3, 4, 0, 2)$ | $01, 04, 12, 13, 23, 24$ | 1 | có, vòng 2 |
| 4 | 0 | $(4, 0, 3, 1, 2)$ | $01, 03, 04, 12, 13, 24$ | 1 | không |
| 5 | 1 | $(3, 2, 1, 0, 4)$ | $01, 03, 14, 23, 24, 34$ | 1 | có, vòng 3 |
| 6 | 0 | $(0, 3, 2, 1, 4)$ | $03, 04, 12, 13, 14, 23$ | 0 | có, vòng 4 |

Trong mỗi lần thử, $H$ là một bản sao có phân phối đều của ngôi nhà, dù $c'$ là gì. Vậy $\mathcal{V}^*$ hỏi 1 với xác suất $36/60 = 3/5$, và một lần thử được giữ với xác suất $\frac12 \cdot \frac25 + \frac12 \cdot \frac35 = \frac12$. Các hàng được giữ là các khung nhìn của bốn vòng, có phân phối của các vòng thật.
:::

@fig:zkpf-simulator cho thấy cùng phép so sánh này cho đồ thị đường đi nhỏ hơn trên bốn đỉnh, bằng phép đếm chính xác và bằng một lần chạy 10000 vòng mỗi loại.

::: figure fig:zkpf-simulator {fig=c9-zkpf-simulator width=0.95}
Các vòng thật và các vòng mô phỏng của chứng minh, với $G_0$ là đồ thị đường đi $0, 1, 2, 3$ và $G_1 = \sigma(G_0)$ với $\sigma = (2, 0, 3, 1)$. Bên kiểm chứng hỏi $c = 1$ khi và chỉ khi $H$ chứa cạnh $01$. Mỗi cặp cột ứng với một trong 12 bản sao $H$, và các cột đếm 10000 vòng thật và 10000 vòng mô phỏng theo bản sao của chúng. Chương trình cũng liệt kê cả 24 khung nhìn thật và cả 24 lần thử được giữ của bộ mô phỏng, và khẳng định rằng hai danh sách bằng nhau. Các cột chỉ khác nhau do ngẫu nhiên, quanh đường nét đứt ở mức $10000/12$.
:::

Vì sao không chạy cả $k$ vòng cùng một lúc, với $k$ bản sao và một câu thách đấu gồm $k$ bit? Sai số đúng đắn vẫn là $2^{-k}$ (@exr:zkpf-parallel). Nhưng khi đó bộ mô phỏng ở trên phải đoán cả $k$ bit cùng một lúc, và nó cần trung bình $2^k$ lần thử. Mục 9.4 trở lại câu hỏi này.

::: check chk:zkpf-simulator
1. Một bên kiểm chứng luôn gửi $c = 0$. Bộ mô phỏng hoạt động thế nào, và nó cần trung bình bao nhiêu lần thử cho một vòng?
2. Bộ mô phỏng làm ra các cuộc trao đổi được chấp nhận mà không có $\sigma$. Vì sao điều này không mâu thuẫn với tính đúng đắn?
3. Bộ mô phỏng dừng sau 40 lần thử trong mỗi vòng. Hãy tìm một cận trên cho khoảng cách biến phân toàn phần giữa đầu ra của bộ mô phỏng và khung nhìn thật khi $k = 100$ vòng.
:::
