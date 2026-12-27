---
title: "Trường hợp xấu nhất là trường hợp trung bình"
source: content/C9-cryptography/06-discrete-logarithms/03-dlgc-self-reduction.md
source_hash: "97b1082d"
translator: agent
reviewed_by: ""
---

Lợi thế trong @def:dlgc-ddh là một giá trị trung bình trên các số mũ phân phối đều $a$, $b$ và $c$. Một bộ phân biệt có lợi thế $0.01$ có thể thất bại trên hầu hết các bộ ba và chỉ đúng trên một vài bộ ba. Nhưng người dùng cuộc trao đổi không đối mặt với một giá trị trung bình: người dùng đối mặt với đúng bộ ba mà phiên làm việc của mình tạo ra. Liệu bài toán quyết định có thể dễ với hầu hết các bộ ba nhưng khó với bộ ba của người dùng này, hoặc ngược lại? Mục này chỉ ra rằng điều đó không thể xảy ra. Trong một nhóm cấp nguyên tố, mọi bộ ba đều biến được thành một bộ ba phân phối đều, nên một bộ phân biệt dùng được trong trường hợp trung bình thì dùng được trên mọi đầu vào.

Lôgarit rời rạc cho thấy ý tưởng này ở dạng đơn giản nhất. Giả sử $\mathcal{A}$ tìm được lôgarit của một phần tử phân phối đều với xác suất $\varepsilon$. Với một $h \in \mathbb{G}$ bất kỳ, rút một $u \in \mathbb{Z}/q\mathbb{Z}$ phân phối đều và chạy $\mathcal{A}$ trên $h g^u$. Phần tử này phân phối đều dù $h$ là gì, vì $u \mapsto h g^u$ là một song ánh từ $\mathbb{Z}/q\mathbb{Z}$ lên $\mathbb{G}$. Nếu $\mathcal{A}$ trả về $x'$ với $g^{x'} = h g^u$, thì $x' - u$ là lôgarit của $h$. Vậy thuật toán mới thành công với xác suất $\varepsilon$ trên mọi $h$. Thuật toán mới kiểm tra câu trả lời của mình bằng một phép lũy thừa, nên $k$ lần chạy độc lập cùng thất bại trên $h$ với xác suất không vượt quá $(1 - \varepsilon)^k$. Một ánh xạ đưa mọi trường hợp cụ thể của một bài toán tới một trường hợp cụ thể phân phối đều, cùng với một cách đi ngược lại từ câu trả lời, là một **phép tự quy dẫn ngẫu nhiên** của bài toán.

Với bài toán quyết định, ánh xạ phải giữ thêm một điều: ánh xạ phải đưa các bộ ba Diffie-Hellman tới các bộ ba Diffie-Hellman, và các bộ ba còn lại tới các bộ ba còn lại. Ta viết $X = g^x$, $Y = g^y$ và $Z = g^z$, và gọi $d = z - xy \in \mathbb{Z}/q\mathbb{Z}$ là độ lệch của bộ ba. Một bộ ba là bộ ba Diffie-Hellman khi và chỉ khi độ lệch của bộ ba bằng 0.

::: lemma lem:dlgc-randomize (Ngẫu nhiên hóa một bộ ba)
Cho $\mathbb{G}$ là một nhóm cyclic cấp nguyên tố $q$ với phần tử sinh $g$, và cho $(X, Y, Z) \in \mathbb{G}^3$. Rút $u$, $v$ và $w$ độc lập và phân phối đều trên $\mathbb{Z}/q\mathbb{Z}$, và đặt
$$ X' = X^w g^u , \qquad Y' = Y g^v , \qquad Z' = Z^w\, Y^u\, X^{wv}\, g^{uv} . $$ {#eq:dlgc-randomize}
Nếu $(X, Y, Z)$ là một bộ ba Diffie-Hellman, thì $(X', Y', Z')$ là một bộ ba phân phối đều trong số các bộ ba Diffie-Hellman. Trong trường hợp còn lại, bộ ba $(X', Y', Z')$ phân phối đều trên $\mathbb{G}^3$. Ánh xạ này dùng $O(\log q)$ phép toán nhóm.
:::

Cốt lõi của chứng minh là một phép tính trên các số mũ. Với $X' = g^{x'}$, $Y' = g^{y'}$ và $Z' = g^{z'}$, ta có $x' = wx + u$, $y' = y + v$ và $z' = wz + uy + wvx + uv$. Khi đó
$$ z' - x'y' = wz + uy + wvx + uv - (wx + u)(y + v) = w(z - xy) . $$ {#eq:dlgc-defect}
Vậy ánh xạ nhân độ lệch với $w$ và dời hai số mũ đầu đi $u$ và $v$. Khi $d = 0$, độ lệch mới bằng 0, và $(x', y')$ phân phối đều. Khi $d \ne 0$, bộ ba $(x', y', wd)$ phân phối đều trên $(\mathbb{Z}/q\mathbb{Z})^3$, vì $w \mapsto wd$ là một song ánh của $\mathbb{Z}/q\mathbb{Z}$ khi $q$ nguyên tố. Chứng minh đầy đủ là @exr:dlgc-randomize. @fig:dlgc-randomize cho thấy cả hai trường hợp trong một nhóm cấp 5, ở đó chương trình đếm cả 125 lựa chọn của $(u, v, w)$.

::: figure fig:dlgc-randomize {fig=c9-dlgc-randomize width=0.95}
Ảnh của hai bộ ba qua @eq:dlgc-randomize trong nhóm cấp 5 sinh bởi $4$ modulo $11$, với cả 125 lựa chọn của $(u, v, w)$. Mỗi ô là một cặp số mũ $(x', y')$, và năm hộp nhỏ của ô là các giá trị $0, 1, \ldots, 4$ của $z'$. (a) Bộ ba Diffie-Hellman $(g, g^2, g^2)$ đi tới mỗi bộ ba trong 25 bộ ba Diffie-Hellman đúng 5 lần, tức là tới hộp $z' = x'y'$ của mỗi ô. (b) Bộ ba $(g, g^2, g^4)$, có độ lệch 2, đi tới mỗi bộ ba trong 125 bộ ba đúng một lần.
:::

Bổ đề cần cấp nguyên tố. Trong $(\mathbb{Z}/p\mathbb{Z})^\times$, độ lệch nằm trong $\mathbb{Z}/(p-1)\mathbb{Z}$, và ánh xạ $w \mapsto wd$ không phải là một song ánh trên đó khi $d$ và $p - 1$ có một ước chung lớn hơn 1, chẳng hạn khi $d$ chẵn. Đây chính là lỗ hổng mà @prop:dlgc-ddh-fails khai thác.

Bây giờ ta dùng bổ đề. Cho $\mathcal{D}$ là một bộ phân biệt cho một nhóm $(\mathbb{G}, q, g)$, và viết
$$ p_{\mathrm{real}} = \Pr[\mathcal{D}(g^a, g^b, g^{ab}) = 1], \qquad p_{\mathrm{rand}} = \Pr[\mathcal{D}(g^a, g^b, g^c) = 1] $$
với $a$, $b$ và $c$ phân phối đều. Lợi thế của $\mathcal{D}$ là $\lvert p_{\mathrm{real}} - p_{\mathrm{rand}} \rvert$.

::: theorem thm:dlgc-self-reduction (Một bộ phân biệt dùng được trung bình thì quyết định được mọi bộ ba)
Cho $\mathcal{D}$ là một bộ phân biệt cho một nhóm cyclic $\mathbb{G}$ cấp nguyên tố $q$, với thời gian $t$ và lợi thế ít nhất là $\varepsilon > 0$, và cho $0 < \delta < 1$. Đặt $n = \lceil 8 \ln(6/\delta) / \varepsilon^2 \rceil$. Có một thuật toán $\mathcal{D}^*$ gọi $\mathcal{D}$ đúng $3n$ lần và dùng thêm $O(n \log q)$ phép toán nhóm. Trên mọi bộ ba $(X, Y, Z) \in \mathbb{G}^3$, thuật toán $\mathcal{D}^*$ trả về 1 nếu đó là một bộ ba Diffie-Hellman và trả về 0 nếu không phải, với xác suất ít nhất là $1 - \delta$.
:::

Kế hoạch của chứng minh có ba bước.

1. Thuật toán $\mathcal{D}^*$ đo $p_{\mathrm{real}}$ và $p_{\mathrm{rand}}$ trên các bộ ba do chính $\mathcal{D}^*$ tạo ra.
2. Thuật toán $\mathcal{D}^*$ ngẫu nhiên hóa đầu vào $n$ lần bằng @lem:dlgc-randomize và đo tần suất $\mathcal{D}$ trả lời 1. Theo bổ đề, tần suất này ước lượng $p_{\mathrm{real}}$ hoặc $p_{\mathrm{rand}}$, tùy theo đầu vào.
3. Thuật toán $\mathcal{D}^*$ trả lời theo ước lượng nào gần với tần suất đo được hơn trong hai ước lượng. Bất đẳng thức Hoeffding chặn xác suất sai.

::: proof
Bước 1. Thuật toán $\mathcal{D}^*$ rút $n$ bộ ba $(g^a, g^b, g^{ab})$ với các $a, b$ mới phân phối đều, và chạy $\mathcal{D}$ trên mỗi bộ ba, với các lựa chọn ngẫu nhiên mới. Gọi $\hat p_{\mathrm{real}}$ là tỉ lệ các lần chạy trả về 1. Theo cùng cách đó, $\mathcal{D}^*$ chạy $\mathcal{D}$ trên $n$ bộ ba $(g^a, g^b, g^c)$ và nhận được tỉ lệ $\hat p_{\mathrm{rand}}$.

Bước 2. Thuật toán $\mathcal{D}^*$ áp dụng @eq:dlgc-randomize cho $(X, Y, Z)$ với $n$ lựa chọn độc lập của $(u, v, w)$, chạy $\mathcal{D}$ trên mỗi ảnh, và gọi $\hat f$ là tỉ lệ các lần chạy trả về 1. Cố định đầu vào. Nếu đầu vào là một bộ ba Diffie-Hellman, thì theo @lem:dlgc-randomize, mỗi ảnh là một bộ ba phân phối đều trong số các bộ ba Diffie-Hellman, và ảnh đó có phân phối của $(g^a, g^b, g^{ab})$ với $a$ và $b$ phân phối đều. Vậy mỗi lần chạy trả về 1 với xác suất $p_{\mathrm{real}}$. Nếu đầu vào không phải là một bộ ba Diffie-Hellman, thì mỗi ảnh phân phối đều trên $\mathbb{G}^3$, tức là có phân phối của $(g^a, g^b, g^c)$, và mỗi lần chạy trả về 1 với xác suất $p_{\mathrm{rand}}$. Trong cả hai trường hợp, $n$ lần chạy là độc lập, vì các lần chạy dùng các $(u, v, w)$ mới và các lựa chọn ngẫu nhiên mới của $\mathcal{D}$. Ký hiệu $f$ là $p_{\mathrm{real}}$ trong trường hợp thứ nhất và là $p_{\mathrm{rand}}$ trong trường hợp thứ hai.

Bước 3. Thuật toán $\mathcal{D}^*$ trả về 1 nếu $\lvert \hat f - \hat p_{\mathrm{real}} \rvert < \lvert \hat f - \hat p_{\mathrm{rand}} \rvert$, và trả về 0 trong trường hợp còn lại. Mỗi đại lượng $\hat p_{\mathrm{real}}$, $\hat p_{\mathrm{rand}}$ và $\hat f$ là trung bình của $n$ biến độc lập nhận giá trị trong $\{0, 1\}$, với các giá trị trung bình lần lượt là $p_{\mathrm{real}}$, $p_{\mathrm{rand}}$ và $f$. Theo bất đẳng thức Hoeffding (@thm:hoeffding), mỗi đại lượng cách giá trị trung bình của chính đại lượng đó một khoảng từ $\varepsilon/4$ trở lên với xác suất không vượt quá $2 e^{-2n(\varepsilon/4)^2} = 2 e^{-n\varepsilon^2/8}$. Theo cận hợp, cả ba đại lượng đều cách giá trị trung bình của mình chưa tới $\varepsilon/4$ với xác suất ít nhất là $1 - 6 e^{-n\varepsilon^2/8} \ge 1 - \delta$, do cách chọn $n$.

Giả sử điều này xảy ra, và đầu vào là một bộ ba Diffie-Hellman, nên $f = p_{\mathrm{real}}$. Khi đó $\lvert \hat f - \hat p_{\mathrm{real}} \rvert \le \lvert \hat f - f \rvert + \lvert p_{\mathrm{real}} - \hat p_{\mathrm{real}} \rvert < \varepsilon/2$. Và
$$ \lvert \hat f - \hat p_{\mathrm{rand}} \rvert \ge \lvert p_{\mathrm{real}} - p_{\mathrm{rand}} \rvert - \lvert \hat f - p_{\mathrm{real}} \rvert - \lvert p_{\mathrm{rand}} - \hat p_{\mathrm{rand}} \rvert > \varepsilon - \tfrac{\varepsilon}{4} - \tfrac{\varepsilon}{4} = \tfrac{\varepsilon}{2} . $$
Vậy $\mathcal{D}^*$ trả về 1. Nếu đầu vào không phải là một bộ ba Diffie-Hellman, cùng lập luận đó, với vai trò của hai ước lượng đổi cho nhau, cho thấy $\mathcal{D}^*$ trả về 0.

Mỗi lần ngẫu nhiên hóa và mỗi bộ ba mẫu tốn $O(\log q)$ phép toán nhóm bằng phép bình phương lặp, và có $3n$ việc như vậy. Có $3n$ lần gọi $\mathcal{D}$.
:::

Thuật toán $\mathcal{D}^*$ cần biết $\varepsilon$, hoặc một cận dưới của $\varepsilon$, để chọn $n$. Thuật toán $\mathcal{D}^*$ không cần biết $p_{\mathrm{real}}$ có lớn hơn $p_{\mathrm{rand}}$ hay không: hai ước lượng cho $\mathcal{D}^*$ biết điều đó. Với một thuật toán sinh nhóm, lợi thế còn là một giá trị trung bình trên các nhóm mà $\mathrm{Gen}$ trả về, và định lý áp dụng được cho mỗi nhóm mà trên đó $\mathcal{D}$ có lợi thế $\varepsilon$. Khi $\varepsilon \ge 1/\mathrm{poly}(\lambda)$, chi phí $3n = O(\log(1/\delta)/\varepsilon^2)$ là đa thức. Ví dụ, với $\varepsilon = 0.01$ và $\delta = 2^{-40}$ ta có $n = \lceil 8 \ln(6 \cdot 2^{40}) / 10^{-4} \rceil = 2361412$, nên $\mathcal{D}^*$ gọi $\mathcal{D}$ khoảng $7.1$ triệu lần.

Vậy trong một nhóm cấp nguyên tố không có bộ ba dễ và bộ ba khó. Hoặc bài toán quyết định khó trong trường hợp trung bình, đúng như giả thiết nói, hoặc bài toán giải được trên mọi đầu vào. Điều tương tự đúng cho bài toán tính toán: với $X' = X g^u$ và $Y' = Y g^v$, câu trả lời $g^{(x+u)(y+v)}$ cho $g^{xy}$ sau khi chia cho $X^v Y^u g^{uv}$.

::: check chk:dlgc-self-reduction
Trong nhóm mẫu, lấy $(X, Y, Z) = (572, 1777, 348)$ và $u = v = 0$, $w = 2$. Tính các số mũ của $(X', Y', Z')$ theo $a = 123$ và $b = 456$, và cho biết ảnh có phải là một bộ ba Diffie-Hellman không.
:::
