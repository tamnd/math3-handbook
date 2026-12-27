---
title: "Mọi mệnh đề có một phép kiểm tra hiệu quả"
source: content/C9-cryptography/09-zero-knowledge/04-zkpf-coloring.md
source_hash: "ab9a6ab0"
translator: agent
reviewed_by: ""
---

Đẳng cấu đồ thị có một hình dạng đặc biệt: một bản sao ngẫu nhiên của $G_0$ trông như nhau, dù nhân chứng là gì. Một cách tô 3 màu của một đồ thị không có bản sao nào như vậy. Tuy thế, với các chiếc hộp của Mục 9.3, bên chứng minh có thể cho thấy rằng nó biết một cách tô màu, mỗi lần một cạnh, và bên kiểm chứng không biết được gì ngoài điều đó.

## Chứng minh cho một cách tô 3 màu

Một [[coloring|cách tô 3 màu]] của một đồ thị $(V, E)$ là một ánh xạ $\chi : V \to \{1, 2, 3\}$ sao cho $\chi(u) \ne \chi(v)$ với mỗi cạnh $uv$ (@def:coloring). Đầu vào chung là đồ thị, và nhân chứng là một cách tô 3 màu. Các chiếc hộp là cam kết
$$ \mathrm{Com}_h(m; r) = (g^r, g^m h^r) $$ {#eq:zkpf-elgamal-commitment}
trong một nhóm có cấp nguyên tố $q$ lấy từ $\mathrm{Gen}(1^{\lvert x \rvert})$, trong đó $x$ là đồ thị. Khóa là nhóm, cùng với $g$ và một phần tử $h$ có phân phối đều. Một chiếc hộp $(A, B)$ cố định $r$ qua $A = g^r$, rồi cố định $g^m = B h^{-r}$, nên nó ràng buộc hoàn hảo, với mọi $h$. Chiếc hộp che giấu nếu bài toán Diffie-Hellman quyết định là khó (@def:dlgc-ddh), vì khi đó $h^r$ trông như một phần tử có phân phối đều. Cả hai tính chất này là nội dung của @exr:zkpf-elgamal-commitment.

Các chiếc hộp ràng buộc với mọi khóa, nên bên chứng minh có thể tự rút khóa, bằng $\mathrm{Setup}(1^{\lvert x \rvert})$, và gửi khóa cùng với các chiếc hộp. Bên kiểm chứng chỉ kiểm tra rằng $\mathrm{Setup}$ có thể trả về khóa này. Khóa không được đến từ bên kiểm chứng, vì ai biết $\log_g h$ thì mở được mọi chiếc hộp. Bên chứng minh rút một khóa mới trong mỗi vòng, nên mỗi vòng là một lần chạy của cùng một giao thức.

::: algorithm alg:zkpf-coloring (Một vòng của chứng minh cho một cách tô 3 màu)
1. đầu vào: một đồ thị $(V, E)$, và với bên chứng minh, một cách tô 3 màu $\chi$
2. bên $\mathcal{P}$: rút một hoán vị $\tau$ có phân phối đều của $\{1, 2, 3\}$ và đặt $m_v := \tau(\chi(v))$ với mỗi đỉnh $v$
3. bên $\mathcal{P}$: rút một khóa mới $pk$ bằng $\mathrm{Setup}(1^{\lvert x \rvert})$, với mỗi đỉnh $v$ rút một $r_v$ có phân phối đều, và gửi $pk$ cùng các chiếc hộp $c_v := \mathrm{Com}_{pk}(m_v; r_v)$
4. bên $\mathcal{V}$: gửi một cạnh $uv \in E$ có phân phối đều; một câu trả lời không phải là cạnh được hiểu là cạnh đầu tiên
5. bên $\mathcal{P}$: gửi các giá trị mở $(m_u, r_u)$ và $(m_v, r_v)$
6. bên $\mathcal{V}$: chấp nhận nếu $\mathrm{Setup}$ có thể trả về $pk$, cả hai giá trị mở đều đúng, $m_u, m_v \in \{1, 2, 3\}$ và $m_u \ne m_v$
:::

Phép đổi tên ở bước 2 là điều làm cho cặp được mở không mang ý nghĩa gì: với mỗi cạnh, $(\tau(\chi(u)), \tau(\chi(v)))$ là một cặp màu khác nhau có phân phối đều, dù $\chi$ là gì. Nếu không có phép đổi tên, một bên kiểm chứng hỏi nhiều cạnh trong nhiều vòng sẽ thấy lại cùng các tên màu và có thể ghép lại cách tô màu. Đoạn mã chạy một vòng với một khóa $h$ mà bên chứng minh đã rút, với bên kiểm chứng được cho dưới dạng một quy tắc từ các chiếc hộp tới một cạnh. Quy tắc này không dùng khóa.

```go file=examples/C9/zkproofs/coloring.go region=coloring
// ColorRound runs one round of the proof that col is a 3-coloring. The
// prover has drawn the key h for this round. It renames the colors by a
// random permutation and puts the color of each vertex in a box. The
// verifier asks for an edge; the prover opens the two boxes at its ends, and
// the verifier checks the openings and that the two colors are different
// colors of {1, 2, 3}.
func ColorRound(h int64, edges [][2]int, col []int64, ask func([]Box) int, r *rand.Rand) bool {
    rename := r.Perm(3)
    m := make([]int64, len(col))
    rs := make([]int64, len(col))
    boxes := make([]Box, len(col))
    for v := range col {
        m[v] = int64(rename[col[v]-1]) + 1
        rs[v] = r.Int64N(Q)
        boxes[v] = Commit(h, m[v], rs[v])
    }
    e := edges[ask(boxes)]
    u, v := e[0], e[1]
    return boxes[u].Opens(h, m[u], rs[u]) && boxes[v].Opens(h, m[v], rs[v]) &&
        m[u] != m[v] && m[u] >= 1 && m[u] <= 3 && m[v] >= 1 && m[v] <= 3
}
```

::: theorem thm:zkpf-coloring (Chứng minh cho một cách tô 3 màu không tiết lộ tri thức)
Giả sử các chiếc hộp ràng buộc hoàn hảo, có một thuật toán hiệu quả kiểm tra được rằng $\mathrm{Setup}$ có thể trả về một khóa, và các chiếc hộp che giấu tính toán, kể cả đối với các kẻ tấn công có lời khuyên. Các chiếc hộp của @eq:zkpf-elgamal-commitment làm được điều này nếu bên kiểm chứng kiểm tra được nhóm và giả thiết Diffie-Hellman quyết định đúng đối với các kẻ tấn công có lời khuyên. Khi đó @alg:zkpf-coloring là một chứng minh tương tác cho tập các đồ thị tô được bằng 3 màu, với sai số đúng đắn $1 - 1/\lvert E \rvert$, và chứng minh này không tiết lộ tri thức tính toán.
:::

::: proof
Tính đầy đủ. Các chiếc hộp của bên chứng minh trung thực đều mở được, và $\tau(\chi(u)) \ne \tau(\chi(v))$ trên mỗi cạnh, vì $\chi$ là một cách tô màu và $\tau$ là đơn ánh.

Tính đúng đắn. Giả sử đồ thị không có cách tô 3 màu nào, và cố định khóa $pk$ cùng các chiếc hộp $c_v$ mà một bên chứng minh gian lận gửi. Nếu $\mathrm{Setup}$ không thể trả về $pk$, bên kiểm chứng bác bỏ. Trái lại, các chiếc hộp ràng buộc hoàn hảo, nên mỗi chiếc hộp có nhiều nhất là một thông điệp mở nó. Đặt $\chi'(v)$ là thông điệp này nếu nó tồn tại và nằm trong $\{1, 2, 3\}$, và $\chi'(v) = 1$ trong các trường hợp còn lại. Khi đó $\chi'$ không phải là một cách tô 3 màu, nên có một cạnh $uv$ với $\chi'(u) = \chi'(v)$. Với cạnh này, mọi câu trả lời của bên chứng minh đều thất bại: hoặc một trong hai chiếc hộp không có giá trị mở nào trong $\{1, 2, 3\}$, hoặc cả hai đều mở được, và chỉ mở thành cùng một màu. Bên kiểm chứng hỏi cạnh này với xác suất ít nhất là $1/\lvert E \rvert$.

Tính không tiết lộ tri thức. Đặt $n = \lvert V \rvert$, cố định một bên kiểm chứng hiệu quả $\mathcal{V}^*$ và lời khuyên $z$ của nó, và đặt $T = \lvert E \rvert \cdot \lvert x \rvert$. Bộ mô phỏng $\mathcal{S}$ rút các lựa chọn ngẫu nhiên của $\mathcal{V}^*$, rồi làm nhiều nhất là $T$ lần thử. Trong một lần thử, bộ mô phỏng rút một khóa mới bằng $\mathrm{Setup}$, một cạnh $u'v'$ có phân phối đều và một cặp màu khác nhau có phân phối đều cho $u'$ và $v'$. Bộ mô phỏng đặt các màu này vào hai chiếc hộp, và đặt màu 1 vào các chiếc hộp của mọi đỉnh khác. Bộ mô phỏng chạy $\mathcal{V}^*$ trên khóa và các chiếc hộp. Nếu $\mathcal{V}^*$ hỏi $u'v'$, bộ mô phỏng mở hai chiếc hộp này và dừng; trái lại, bộ mô phỏng đưa $\mathcal{V}^*$ về trạng thái cũ và thử lại. Sau $T$ lần thử thất bại, bộ mô phỏng trả về “thất bại”.

So sánh $\mathcal{S}$ với một bộ mô phỏng $\mathcal{S}'$ giống hệt, trừ một điều: $\mathcal{S}'$ biết $\chi$ và điền vào các chiếc hộp như bên chứng minh trung thực, với một $\tau$ mới trong mỗi lần thử. Trong $\mathcal{S}'$, khóa và các chiếc hộp không phụ thuộc vào phép đoán $u'v'$. Vậy một lần thử thành công với xác suất đúng bằng $1/\lvert E \rvert$. Trong một lần thử thành công, khóa, các chiếc hộp và cạnh có phân phối của vòng thật. Thật vậy, phép đoán độc lập với khóa và các chiếc hộp, nên điều kiện rằng phép đoán bằng câu trả lời của $\mathcal{V}^*$ không làm thay đổi phân phối của chúng. Cặp được mở là $(\tau(\chi(u')), \tau(\chi(v')))$, như trong vòng thật. Vậy đầu ra của $\mathcal{S}'$ chỉ khác khung nhìn thật khi mọi lần thử đều thất bại, với xác suất $(1 - 1/\lvert E \rvert)^T \le \exp(-T/\lvert E \rvert) = \exp(-\lvert x \rvert)$.

Trong $\mathcal{S}$ và $\mathcal{S}'$, hai chiếc hộp được mở chứa một cặp màu khác nhau có phân phối đều; ở bộ mô phỏng thứ hai, điều này đúng vì $\tau$ có phân phối đều và $\chi(u') \ne \chi(v')$. Khác biệt duy nhất nằm ở $N = T(n - 2)$ chiếc hộp không bao giờ được mở: màu 1 trong $\mathcal{S}$, các màu $\tau(\chi(w))$ trong $\mathcal{S}'$. Giả sử $\mathcal{D}$ phân biệt các đầu ra của $\mathcal{S}$ và $\mathcal{S}'$ với lợi thế $\Delta$ (@def:secd-distinguisher). Ta dựng một kẻ tấn công $\mathcal{B}$ có $(x, w, z)$ làm lời khuyên và chơi một trò chơi che giấu với $T$ khóa và $n - 2$ chiếc hộp cho mỗi khóa. Kẻ tấn công này rút mọi phép đoán và mọi $\tau$, và tự làm các chiếc hộp được mở bằng các khóa. Nó nêu ra hai danh sách gồm $N$ thông điệp, nhận $N$ chiếc hộp từ người thách đấu, chạy các lần thử với $\mathcal{V}^*$ và trả về câu trả lời của $\mathcal{D}$. Đầu ra của nó là đầu ra của $\mathcal{S}$ trong thế giới này và là đầu ra của $\mathcal{S}'$ trong thế giới kia. Lập luận lai (@thm:secd-hybrid), đổi mỗi lần một chiếc hộp, cho một kẻ tấn công chống lại một chiếc hộp với lợi thế ít nhất là $\Delta / (2N)$. Kẻ tấn công này tự rút các khóa khác, và tự làm các chiếc hộp khác bằng các khóa. Vì $N$ là đa thức theo $\lvert x \rvert$ và các chiếc hộp che giấu, $\Delta$ là không đáng kể. Cùng với cận cho $\mathcal{S}'$, đầu ra của $\mathcal{S}$ không phân biệt được về mặt tính toán với khung nhìn thật. Bộ mô phỏng chạy trong thời gian bằng $T$ lần chi phí của $n$ chiếc hộp và một lần chạy $\mathcal{V}^*$, và thời gian này là đa thức.
:::

Định lý nói về một vòng, với sai số $1 - 1/\lvert E \rvert$. Với $k$ vòng nối tiếp nhau, sai số là $(1 - 1/\lvert E \rvert)^k$, theo lập luận của Mục 9.1. Tính không tiết lộ tri thức cũng còn giữ được: định nghĩa của ta cho mỗi bên kiểm chứng một lời khuyên $z$, và với lời khuyên, các chứng minh không tiết lộ tri thức vẫn không tiết lộ tri thức khi chúng chạy lần lượt cái này sau cái kia [@goldreich2001, Mục 4.3.4]. Bộ mô phỏng cho $k$ vòng chạy bộ mô phỏng một vòng $k$ lần, và lời khuyên của vòng $i$ là khung nhìn của các vòng trước nó.

::: example ex:zkpf-petersen (Một vòng cho đồ thị Petersen)
[[petersen-graph|Đồ thị Petersen]] có các đỉnh là các tập con 2 phần tử của $\{1, 2, 3, 4, 5\}$, kề nhau khi chúng rời nhau (@def:graph-petersen). Ký hiệu tập con $\{1, 2\}$ là 12. Có một cách tô 3 màu gán màu 1 cho bốn tập con chứa 1, màu 2 cho ba tập con chứa 2 nhưng không chứa 1, và màu 3 cho 34, 35 và 45. Hai tập con rời nhau nhận các màu khác nhau. Nếu cả hai nhận màu 1, chúng sẽ có chung phần tử 1, và nếu cả hai nhận màu 2, chúng sẽ có chung phần tử 2. Các tập con có màu 3 nằm trong $\{3, 4, 5\}$, và tập này không có hai tập con 2 phần tử nào rời nhau.

Trong nhóm mẫu, bên chứng minh rút khóa $h = 4^{700} = 854$ và phép đổi tên $\tau$ với $1 \mapsto 2$, $2 \mapsto 3$, $3 \mapsto 1$. Bên chứng minh gửi $h$ và mười chiếc hộp. Bên kiểm chứng hỏi cạnh từ 12 tới 35. Bên chứng minh mở chiếc hộp của 12 thành $(m, r) = (2, 11)$, và chiếc hộp của 35 thành $(1, 22)$. Victor đối chiếu $(4^{11}, 4^2 \cdot 854^{11}) = (81, 856)$ và $(4^{22}, 4 \cdot 854^{22}) = (444, 1254)$ với các chiếc hộp, và kiểm tra rằng $2 \ne 1$. @fig:zkpf-coloring cho thấy vòng này. Trong một nhóm nhỏ như vậy, ai cũng tìm được lôgarit, nên các chiếc hộp này không che giấu gì; các con số chỉ cho thấy các bước.

Đồ thị có 15 cạnh, nên một vòng có sai số $14/15$. Vì $15/14$ gần 1, cần rất nhiều vòng: số $k$ nhỏ nhất với $(14/15)^k < 2^{-40}$ là $k = 402$, theo phép tính chính xác với các số nguyên, vì $(14/15)^{401} \approx 9.65 \cdot 10^{-13}$ vẫn lớn hơn $2^{-40} \approx 9.09 \cdot 10^{-13}$. @fig:zkpf-rounds so sánh số này với 40 vòng của chứng minh cho đẳng cấu đồ thị.
:::

::: figure fig:zkpf-coloring {fig=c9-zkpf-coloring width=0.95}
(a) Đồ thị Petersen với cách tô màu của @ex:zkpf-petersen; mỗi đỉnh mang màu của nó, và tên của đỉnh ở bên cạnh. (b) Những gì bên kiểm chứng thấy trong một vòng: mười chiếc hộp. Tám chiếc hộp vẫn đóng, và hai chiếc hộp ở hai đầu của cạnh được hỏi, từ 12 tới 35, được mở, với các màu đã đổi tên là 2 và 1.
:::

::: figure fig:zkpf-rounds {fig=c9-zkpf-rounds width=0.95}
Sai số đúng đắn sau $k$ vòng, trên một thang các lũy thừa của 2. Chứng minh cho đẳng cấu đồ thị chia đôi sai số trong mỗi vòng và đạt $2^{-40}$ sau 40 vòng. Chứng minh cho một cách tô 3 màu của đồ thị Petersen nhân sai số với $14/15$ và cần 402 vòng; chương trình kiểm tra $(14/15)^{402} < 2^{-40} \le (14/15)^{401}$ bằng các phân số chính xác.
:::

## Tất cả các mệnh đề có một phép kiểm tra hiệu quả

Lấy một tập $L$ bất kỳ các xâu với một quan hệ $R$ mà một thuật toán hiệu quả kiểm tra được, sao cho $x \in L$ khi và chỉ khi có một $w$ độ dài đa thức thỏa mãn $(x, w) \in R$. Nói một cách đơn giản, đây là lớp NP của D14. Cook chỉ ra rằng bài toán thỏa được của các công thức khó ít nhất bằng mọi bài toán như vậy [@cook1971], Karp quy dẫn bài toán này về nhiều bài toán khác [@karp1972], và bài toán tô 3 màu đồ thị nằm trong số đó [@stockmeyer1973; @garey1979]. Gộp lại, các kết quả này cho một ánh xạ hiệu quả $x \mapsto G_x$ tới các đồ thị, trong đó $G_x$ tô được bằng 3 màu khi và chỉ khi $x \in L$, và một ánh xạ hiệu quả từ một nhân chứng $w$ tới một cách tô 3 màu của $G_x$. Bên chứng minh và bên kiểm chứng cùng tính $G_x$, và bên chứng minh chạy @alg:zkpf-coloring với cách tô màu mà nó có được từ $w$.

Kết quả là định lý của Goldreich, Micali và Wigderson [@gmw1991]: nếu các chiếc hộp tồn tại, thì mọi mệnh đề có một phép kiểm tra hiệu quả đều có một chứng minh không tiết lộ tri thức tính toán. Theo Mục 9.3, các chiếc hộp cũng có thể đến từ một bộ sinh giả ngẫu nhiên. Với các chiếc hộp của Naor, bên kiểm chứng rút một khóa $\rho$ trong mỗi vòng và gửi khóa này trước. Các chiếc hộp này che giấu với mọi $\rho$, và chúng ràng buộc trừ một tỉ lệ $2^{-n}$ các khóa, và điều này cộng thêm một lượng không vượt quá $2^{-n}$ vào sai số đúng đắn của vòng. Chứng minh này tổng quát và chậm. Đồ thị $G_x$ lớn hơn nhiều so với $x$, và số vòng rất lớn. Phần còn lại của chương chuyển sang các chứng minh cho các mệnh đề về nhóm, và các chứng minh này ngắn.

Liệu các vòng có thể chạy cùng một lúc, với mọi chiếc hộp trong một thông điệp và một cạnh cho mỗi bản sao? Sai số đúng đắn vẫn là $(1 - 1/\lvert E \rvert)^k$. Nhưng bộ mô phỏng ở trên thất bại với dạng song song này (@exr:zkpf-gmw-parallel). Lấy số bản sao lớn đến mức sai số là không đáng kể. Goldreich và Krawczyk chứng minh rằng khi đó không bộ mô phỏng nào chỉ chạy $\mathcal{V}^*$ như một chương trình con có thể hoạt động được, trừ khi mọi bài toán trong NP có một thuật toán ngẫu nhiên hiệu quả [@goldreichkrawczyk1996]. Năm 2021, Holmgren, Lombardi và Rothblum chỉ ra rằng dạng song song nói chung không có tính không tiết lộ tri thức. Họ giả thiết rằng một bài toán về các phương trình tuyến tính có nhiễu là khó, đó là bài toán học với lỗi (learning with errors) [@holmgren2021].

::: check chk:zkpf-coloring
1. Vì sao bên chứng minh rút một phép đổi tên $\tau$ mới trong mỗi vòng? Một bên kiểm chứng có thể biết được gì sau nhiều vòng nếu $\tau$ cố định?
2. Một đồ thị có 3 cạnh. Cần bao nhiêu vòng để đưa sai số đúng đắn xuống dưới $2^{-10}$?
3. Trong chứng minh tính đúng đắn, các chiếc hộp phải ràng buộc hoàn hảo. Một bên chứng minh mở được một chiếc hộp theo hai cách sẽ gian lận ở đâu?
:::
