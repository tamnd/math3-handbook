---
title: "Gói một khóa"
source: content/C9-cryptography/05-rsa-encryption/02-rsac-hybrid.md
source_hash: "1e368b2d"
translator: agent
reviewed_by: ""
---

Một phép toán với khóa công khai tốn một phép lũy thừa theo môđun một số có hàng nghìn bit, và một bản mã của RSA có kích thước của $N$, bất kể thông điệp là gì. Một hệ mã đối xứng của Chương 3 nhanh hơn rất nhiều và chỉ thêm vài byte. Vì vậy các hệ thống thực tế chỉ dùng khóa công khai để gửi một khóa đối xứng mới, và hệ mã đối xứng mang thông điệp, như @fig:rsac-hybrid cho thấy. Mục này định nghĩa nửa thứ nhất và chứng minh rằng cặp này an toàn khi mỗi nửa an toàn.

## Đóng gói khóa

Nửa khóa công khai không cần mã hóa một thông điệp được chọn. Nửa này chỉ cần tạo ra một khóa ngẫu nhiên cùng với một cách để chuyển khóa đó đi.

::: definition def:rsac-kem (Cơ chế đóng gói khóa)
Một **cơ chế đóng gói khóa** với các khóa có độ dài $\ell(\lambda)$ là một bộ ba thuật toán hiệu quả.

- Thuật toán $\mathrm{Gen}(1^\lambda)$ trả về một cặp $(pk, sk)$.
- Thuật toán $\mathrm{Encaps}(pk)$ thực hiện các lựa chọn ngẫu nhiên và trả về một cặp $(c, k)$, trong đó $k \in \{0,1\}^{\ell(\lambda)}$ là khóa và $c$ là bản đóng gói của khóa này.
- Thuật toán $\mathrm{Decaps}(sk, c)$ trả về một khóa hoặc ký hiệu $\bot$.

Cơ chế là đúng nếu $\mathrm{Decaps}(sk, c) = k$ với mọi $(pk, sk)$ do $\mathrm{Gen}$ trả về và mọi đầu ra $(c, k)$ của $\mathrm{Encaps}(pk)$. Trong trò chơi chọn bản mã, người thách đấu $\mathcal{C}$ chọn $(pk, sk) \leftarrow \mathrm{Gen}(1^\lambda)$, $(c^*, k_0) \leftarrow \mathrm{Encaps}(pk)$, một khóa phân phối đều $k_1 \in \{0,1\}^{\ell(\lambda)}$ và một bit $\beta$. Sau đó $\mathcal{A}$ nhận $pk$, $c^*$ và $k_\beta$. Kẻ tấn công có thể gửi mọi $c \ne c^*$ và nhận $\mathrm{Decaps}(sk, c)$. Cuối cùng, kẻ tấn công trả về một bit $\beta'$. Cơ chế có độ an toàn CCA nếu với mọi kẻ tấn công hiệu quả $\mathcal{A}$, lợi thế $\mathrm{Adv}_{KEM}(\mathcal{A}) = |\Pr[\beta' = \beta] - 1/2|$ là không đáng kể. Khi không có truy vấn, trò chơi này định nghĩa độ an toàn CPA.
:::

Vậy khóa phải trông như phân phối đều, ngay cả khi đặt cạnh bản đóng gói của khóa và các câu trả lời cho mọi bản đóng gói khác. Từ một hệ mã hóa khóa công khai cho các thông điệp $\ell$ bit, ta có ngay một cơ chế: chọn $k$ rồi mã hóa $k$. @sec:rsac-padding dựng một cơ chế trực tiếp từ RSA, với $c = x^e \bmod N$ cho một $x$ ngẫu nhiên và một khóa được dẫn xuất từ $x$.

## Hệ mã hóa lai

Cho $(\mathrm{Gen}_K, \mathrm{Encaps}, \mathrm{Decaps})$ là một cơ chế với các khóa có độ dài $\ell$, và cho $(\mathrm{Enc}_S, \mathrm{Dec}_S)$ là một hệ mã của Chương 3 có khóa là các xâu phân phối đều độ dài $\ell$. **Mã hóa lai** ghép hai phần này thành một hệ mã hóa khóa công khai.

- Thuật toán sinh khóa là $\mathrm{Gen} = \mathrm{Gen}_K$.
- Thuật toán $\mathrm{Enc}(pk, m)$: lấy $(c_1, k) \leftarrow \mathrm{Encaps}(pk)$ và $c_2 \leftarrow \mathrm{Enc}_S(k, m)$. Trả về $(c_1, c_2)$.
- Thuật toán $\mathrm{Dec}(sk, (c_1, c_2))$: đặt $k = \mathrm{Decaps}(sk, c_1)$. Nếu $k = \bot$ thì trả về $\bot$, và trong trường hợp ngược lại thì trả về $\mathrm{Dec}_S(k, c_2)$.

Tính đúng suy ra từ tính đúng của hai phần. Mỗi thông điệp nhận một khóa mới, nên hệ mã chỉ cần chống lại một bản mã thách đấu. Độ an toàn trước tấn công chọn bản mã của hệ mã là độ an toàn của @def:symc-cca, trong đó kẻ tấn công còn có thể đặt lấy các bản mã, nhưng chứng minh dưới đây chỉ yêu cầu giải mã.

::: theorem thm:rsac-hybrid (Hệ mã hóa lai có độ an toàn CCA)
Với mọi kẻ tấn công $\mathcal{A}$ chống lại hệ mã hóa lai trong trò chơi chọn bản mã (@def:rsac-pke-security), có một kẻ tấn công $\mathcal{B}_1$ chống lại cơ chế và một kẻ tấn công $\mathcal{B}_2$ chống lại hệ mã, và hai kẻ tấn công này thỏa mãn cận sau. Hai kẻ tấn công này có thời gian chạy xấp xỉ thời gian chạy của $\mathcal{A}$, số truy vấn giải mã của mỗi kẻ tấn công không vượt quá số truy vấn giải mã của $\mathcal{A}$, và
$$ \mathrm{Adv}(\mathcal{A}) \le 2\,\mathrm{Adv}_{KEM}(\mathcal{B}_1) + \mathrm{Adv}_{S}(\mathcal{B}_2) . $$ {#eq:rsac-hybrid-bound}
Vậy nếu cơ chế và hệ mã có độ an toàn CCA thì hệ mã hóa lai cũng có độ an toàn CCA, và theo @prop:rsac-one-message, hệ mã hóa lai vẫn có độ an toàn này với nhiều bản mã thách đấu.
:::

::: proof
Trò chơi của @def:rsac-pke-security có một bản mã thách đấu. Gọi Trò chơi 0 là trò chơi này cho hệ mã hóa lai. Trong Trò chơi 0, người thách đấu $\mathcal{C}$ chọn $(c_1^*, k^*) \leftarrow \mathrm{Encaps}(pk)$ ngay khi trò chơi bắt đầu (việc chọn sớm này không làm thay đổi trò chơi), và tạo bản mã thách đấu dưới dạng $c_2^* \leftarrow \mathrm{Enc}_S(k^*, m_b)$. Một truy vấn $(c_1, c_2) \ne (c_1^*, c_2^*)$ nhận câu trả lời $\mathrm{Dec}_S(\mathrm{Decaps}(sk, c_1), c_2)$, hoặc $\bot$. Nếu $c_1 = c_1^*$ thì theo tính đúng ta có $\mathrm{Decaps}(sk, c_1^*) = k^*$. Trò chơi 1 giống như vậy, trừ một điểm: một khóa phân phối đều $k'$ thế chỗ của $k^*$, cả trong $c_2^*$ lẫn trong các câu trả lời cho những truy vấn có $c_1 = c_1^*$. Gọi $P_j$ là xác suất để $b' = b$ trong Trò chơi $j$.

Kẻ tấn công $\mathcal{B}_1$ nhận $pk$, $c^*$ và $k_\beta$. Kẻ tấn công $\mathcal{B}_1$ chọn $b$, chạy $\mathcal{A}$ với $pk$, và trả lời cặp thách đấu $m_0, m_1$ bằng $(c^*, \mathrm{Enc}_S(k_\beta, m_b))$. Một truy vấn $(c_1, c_2)$ có $c_1 \ne c^*$ được chuyển đến máy tiên tri của chính $\mathcal{B}_1$, máy này trả về $\mathrm{Decaps}(sk, c_1)$, và $\mathcal{B}_1$ hoàn tất phép giải mã. Một truy vấn có $c_1 = c^*$ được giải mã bằng $k_\beta$. Nếu $\beta = 0$ thì đây là Trò chơi 0, và nếu $\beta = 1$ thì đây là Trò chơi 1. Kẻ tấn công $\mathcal{B}_1$ trả về $\beta' = 0$ nếu $b' = b$, và trả về $\beta' = 1$ trong trường hợp ngược lại. Khi đó $\Pr[\beta' = \beta] = \frac12 P_0 + \frac12 (1 - P_1)$, nên $|P_0 - P_1| = 2\,\mathrm{Adv}_{KEM}(\mathcal{B}_1)$.

Kẻ tấn công $\mathcal{B}_2$ chơi trò chơi của @def:symc-cca dưới một khóa $k'$ mà nó không biết. Kẻ tấn công $\mathcal{B}_2$ tự chạy $\mathrm{Gen}_K$, tính $(c_1^*, k^*) \leftarrow \mathrm{Encaps}(pk)$ ngay từ đầu, trước khi $\mathcal{A}$ hỏi bất cứ điều gì, và không dùng $k^*$. Sau đó $\mathcal{B}_2$ đưa $pk$ cho $\mathcal{A}$. Kẻ tấn công $\mathcal{B}_2$ chuyển $m_0, m_1$ cho người thách đấu của chính mình, nhận $c_2^*$, và đưa $(c_1^*, c_2^*)$ cho $\mathcal{A}$. Kẻ tấn công $\mathcal{B}_2$ trả lời một truy vấn có $c_1 \ne c_1^*$ bằng $sk$. Một truy vấn $(c_1^*, c_2)$ có thể đến trước hoặc sau bản mã thách đấu, và @def:symc-cca cho phép truy vấn giải mã vào bất kỳ lúc nào. Sau bản mã thách đấu, truy vấn đó có $c_2 \ne c_2^*$. Vậy $\mathcal{B}_2$ có thể gửi $c_2$ đến máy tiên tri giải mã của chính mình, máy này dùng $k'$. Đây là Trò chơi 1, với bit của người thách đấu của $\mathcal{B}_2$ đóng vai $b$. Vậy $\mathcal{B}_2$ trả về $b'$, và $|P_1 - \frac12| = \mathrm{Adv}_S(\mathcal{B}_2)$.

Cuối cùng ta có $\mathrm{Adv}(\mathcal{A}) = |P_0 - \frac12| \le |P_0 - P_1| + |P_1 - \frac12|$, và đây là @eq:rsac-hybrid-bound.
:::

Cùng chứng minh này, khi không có truy vấn giải mã, chỉ ra rằng một cơ chế có độ an toàn CPA và một hệ mã an toàn với một thông điệp tạo thành một hệ mã hóa có độ an toàn CPA.

::: example ex:rsac-hybrid-sizes (Chi phí của hai nửa)
Với một môđun 2048 bit, một lần đóng gói là một phép lũy thừa theo môđun $N$, và $c_1$ có 2048 bit. Khi đó một thông điệp $2^{20}$ byte tốn một phép lũy thừa cùng với công việc của hệ mã đối xứng, và bản mã dài hơn $c_2$ đúng 256 byte. Nếu mã hóa cùng thông điệp đó bằng RSA theo từng phần ít hơn 256 byte thì sẽ cần nhiều hơn $2^{20}/256 = 4096$ phép lũy thừa.
:::

::: pitfall pit:rsac-hybrid-weak-part (Một nửa yếu phá cả cặp)
@thm:rsac-hybrid cần cả hai nửa có độ an toàn CCA. Với một cơ chế có độ an toàn CCA nhưng một hệ mã ở chế độ bộ đếm, một kẻ tấn công lật các bit của $c_2^*$, yêu cầu giải mã $(c_1^*, c_2)$, và đọc được $m_b$ với các bit đã bị đổi (@prop:symc-malleable). Truy vấn này được phép, vì $(c_1^*, c_2) \ne (c_1^*, c_2^*)$.
:::

::: check chk:rsac-hybrid
1. Trong hệ mã hóa lai, phần nào của bản mã thay đổi nếu cùng một thông điệp được mã hóa hai lần dưới cùng một $pk$?
2. Trong chứng minh, vì sao $\mathcal{B}_2$ được phép gửi $c_2$ đến máy tiên tri của mình khi $\mathcal{A}$ hỏi $(c_1^*, c_2)$?
3. Giả sử $\mathrm{Adv}_{KEM}(\mathcal{B}_1) \le 2^{-60}$ và $\mathrm{Adv}_S(\mathcal{B}_2) \le 2^{-60}$. Cận @eq:rsac-hybrid-bound cho cận nào đối với $\mathrm{Adv}(\mathcal{A})$?
:::
