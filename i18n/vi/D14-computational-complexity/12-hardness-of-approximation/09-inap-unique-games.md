---
title: "Trò chơi duy nhất"
source: content/D14-computational-complexity/12-hardness-of-approximation/09-inap-unique-games.md
source_hash: "68925518"
translator: agent
reviewed_by: ""
---

Đối với MAX-CUT, chương này có tỉ số $0.878\dots$ từ một thuật toán và giới hạn $0.941\dots$ từ định lý Håstad. Có thể cải thiện con số nào trong hai con số đó? Năm 2002, Khot đặt ra một câu hỏi về phủ nhãn mà câu trả lời sẽ quyết định điều này [@khot2002].

## Giả thuyết

Trong một thể hiện của bài toán phủ nhãn, nhãn của $u$ xác định nhãn của $v$, nhưng chiều ngược lại thì không. Trong @prop:inap-label-gap, nhiều phép gán của một mệnh đề tuyển cho một biến cùng một giá trị. Bây giờ ta đòi hỏi mỗi nhãn trong hai nhãn xác định nhãn kia.

::: definition def:inap-unique-games (Trò chơi duy nhất, giả thuyết trò chơi duy nhất) {lean="none: một giả thuyết về các phép quy dẫn không có trong thư viện này"}
Một *trò chơi duy nhất* với $k$ nhãn là một thể hiện của bài toán phủ nhãn với $|\Sigma_U| = |\Sigma_V| = k$ trong đó mỗi hàm $\pi_e$ là một song ánh.

[[unique-games-conjecture|**Giả thuyết trò chơi duy nhất**]] nói rằng: với mọi $\varepsilon > 0$ và $\delta > 0$ sao cho $\varepsilon + \delta < 1$, có một số $k$ sao cho việc phân biệt các trò chơi duy nhất $\Gamma$ có $k$ nhãn và $\mathrm{val}(\Gamma) \geq 1 - \varepsilon$ với các trò chơi có $\mathrm{val}(\Gamma) \leq \delta$ là $\mathrm{NP}$-khó.
:::

Phần thứ hai của khung này là một giả thuyết, không phải một định lý. Cuốn sách này không chứng minh giả thuyết đó, và mỗi kết quả cần đến giả thuyết đều nói rõ điều này.

Trò chơi thứ hai của @ex:inap-label-cover là một trò chơi duy nhất với hai nhãn và giá trị $\frac34$. Một họ lớn hơn là các phương trình tuyến tính với hai biến: cạnh $(u, v)$ đòi hỏi $\ell(v) = \ell(u) + c$ theo môđun $k$, với một số $c$ cho mỗi cạnh.

Không thể thay số $1 - \varepsilon$ bằng $1$, nếu $\mathrm{P} \neq \mathrm{NP}$. Nếu một trò chơi duy nhất có một cách gán nhãn thỏa mãn mọi cạnh, thì ta tìm được cách gán nhãn đó trong thời gian đa thức: trong mỗi thành phần liên thông, một nhãn xác định mọi nhãn khác (@exr:inap-unique-perfect). Trong giả thuyết, có một ít cạnh bị sai, và không ai nói đó là những cạnh nào.

::: theorem thm:inap-kkmo (Khot, Kindler, Mossel và O'Donnell) {lean="none: một định lý được phát biểu mà không chứng minh, và định lý này cần một giả thuyết"}
Nếu giả thuyết trò chơi duy nhất đúng, thì với mỗi $\varepsilon > 0$, việc xấp xỉ MAX-CUT với tỉ số $\alpha + \varepsilon$ là $\mathrm{NP}$-khó. Ở đây $\alpha = 0.878567\dots$ là hằng số của @thm:inap-goemans-williamson.
:::

Ta phát biểu định lý này mà không chứng minh [@khotkindlermosselodonnell2007]. Số $\alpha$ xuất phát từ một bài toán hình học và một thuật toán. Dưới giả thuyết trò chơi duy nhất, số này là ranh giới: thuật toán với các bit ngẫu nhiên trung bình đạt $\alpha - \varepsilon$ với mỗi số hữu tỉ $\varepsilon \in (0, \frac12)$, còn $\alpha + \varepsilon$ là $\mathrm{NP}$-khó. Chứng minh viết một nhãn thành một từ gồm $2^k$ bit và kiểm tra từ này bằng hai bit. Chứng minh dùng định lý của Mossel, O'Donnell và Oleszkiewicz nói rằng hàm đa số là ổn định nhất (“majority is stablest”): xét các hàm của nhiều bit nhận hai giá trị với tần suất bằng nhau và trong đó mỗi bit có ảnh hưởng nhỏ. Trong số các hàm này, hàm đa số ít nhạy với nhiễu nhất, sai khác một sai số dần tới $0$ cùng với các ảnh hưởng.

## Hai nhãn đối hai nhãn

Một dạng yếu hơn của giả thuyết là một định lý. Trong một *trò chơi hai đối hai*, cả hai bảng chữ cái đều có $2k$ nhãn. Với mỗi cạnh $e = (u, v)$, các nhãn của $u$ được chia thành $k$ cặp, các nhãn của $v$ được chia thành $k$ cặp, và có một song ánh cho trước giữa hai danh sách cặp. Một cách gán nhãn thỏa mãn $e$ nếu song ánh đưa cặp của $\ell(u)$ tới cặp của $\ell(v)$.

::: theorem thm:inap-two-to-two (Trò chơi hai đối hai) {lean="none: một định lý của Khot, Minzer và Safra, được phát biểu mà không chứng minh"}
Với mọi $\varepsilon > 0$ và $\delta > 0$ sao cho $\varepsilon + \delta < 1$, có một số $k$ với tính chất sau. Việc phân biệt các trò chơi hai đối hai có $2k$ nhãn và giá trị ít nhất là $1 - \varepsilon$ với các trò chơi có giá trị nhiều nhất là $\delta$ là $\mathrm{NP}$-khó.
:::

Khot, Minzer và Safra hoàn tất chứng minh [@khotminzersafra2023]. Ta phát biểu định lý mà không chứng minh. Định lý này cho một khoảng cách đối với các trò chơi duy nhất trong đó có thể thỏa mãn khoảng một nửa số cạnh.

::: corollary cor:inap-half-unique (Trò chơi duy nhất với một nửa số cạnh) {lean="none: dựa trên một định lý của Khot, Minzer và Safra, được phát biểu mà không chứng minh"}
Theo định lý về các trò chơi hai đối hai (@thm:inap-two-to-two), khẳng định sau đúng. Với mọi $\varepsilon > 0$ và $\delta > 0$ sao cho $\varepsilon + \delta < 1$, có một số $k$ với tính chất sau. Việc phân biệt các trò chơi duy nhất có $k$ nhãn và giá trị ít nhất là $\frac{1 - \varepsilon}{2}$ với các trò chơi có giá trị nhiều nhất là $\frac{\delta}{2}$ là $\mathrm{NP}$-khó.
:::

::: proof
Thay mỗi cạnh $e$ của một trò chơi hai đối hai bằng hai cạnh song song với các song ánh. Nếu $e$ đưa cặp $\{a, a'\}$ tới cặp $\{b, b'\}$, thì cạnh thứ nhất có $a \mapsto b$, $a' \mapsto b'$, và cạnh thứ hai có $a \mapsto b'$, $a' \mapsto b$. Một cách gán nhãn thỏa mãn $e$ thì thỏa mãn đúng một trong hai cạnh mới. Một cách gán nhãn vi phạm $e$ thì vi phạm cả hai. Vậy mỗi cách gán nhãn thỏa mãn một tỉ lệ các cạnh đúng bằng một nửa tỉ lệ cũ, và giá trị được chia cho $2$.
:::

Giả thuyết trò chơi duy nhất đòi hỏi giá trị $1 - \varepsilon$ thay cho $\frac{1 - \varepsilon}{2}$. Hệ quả này không cho điều đó.

## Những gì đã biết vào ngày viết

Đây là tình trạng vào ngày 27 tháng 12 năm 2026, trong phạm vi mà cuốn sách này đã kiểm tra. Các định lý ở trên đã được công bố và được bình duyệt. Đối với chính giả thuyết trò chơi duy nhất, ta không biết chứng minh nào đã được bình duyệt. Một bản thảo ngày 23 tháng 9 năm 2026 tuyên bố có một chứng minh, bằng một phép quy dẫn từ $\mathrm{3SAT}$ [@openai2026av]. Một bản thảo thứ hai cùng ngày tuyên bố có một khoảng cách $1$ đối với $\delta$ cho các trò chơi trong đó mỗi nhãn ở bên phải xuất phát từ đúng hai nhãn ở bên trái [@openai2026aw]. Hai bản thảo khác của ngày đó tuyên bố tính $\mathrm{NP}$-khó mà không cần giả thuyết: đối với MAX-CUT với mỗi tỉ số cố định lớn hơn $\alpha$ [@openai2026ay], và đối với phủ đỉnh với mỗi tỉ số cố định nhỏ hơn $2$ [@openai2026az]. Bản thảo thứ năm, ngày 24 tháng 9 năm 2026, nói về các đồ thị có $n$ đỉnh. Với mỗi $\delta$ sao cho $0 < \delta < \frac13$, bản thảo này tuyên bố rằng việc phân biệt hai nhóm sau là $\mathrm{NP}$-khó: các đồ thị có một phép tô màu hợp lệ với $3$ màu, và các đồ thị không có tập độc lập gồm $\delta n$ đỉnh [@openai2026ax]. Một bản thảo tháng 10 năm 2026 của Fei, Minzer và Wang nói về các trò chơi trong đó mỗi nhãn ở bên phải xuất phát từ đúng bốn nhãn ở bên trái. Với mỗi $\varepsilon > 0$, bản thảo này tuyên bố có một khoảng cách $1$ đối với $\varepsilon$ [@feiminzerwang2026]. Ta không tìm thấy bản được bình duyệt nào của sáu bản thảo này. Trong cuốn sách này, giả thuyết vẫn là một giả thuyết, và không chứng minh nào dựa trên các tuyên bố này.

::: check chk:inap-unique-games
1. Những thể hiện nào sau đây của bài toán phủ nhãn là trò chơi duy nhất: trò chơi thứ nhất của @ex:inap-label-cover, trò chơi thứ hai của ví dụ đó, các thể hiện của @prop:inap-label-gap?
2. Vì sao @thm:inap-kkmo không nói rằng không thể xấp xỉ MAX-CUT với tỉ số $0.9$ nếu $\mathrm{P} \neq \mathrm{NP}$?
3. Chỉ ra rằng mỗi trò chơi duy nhất với $k$ nhãn có giá trị ít nhất là $\frac1k$.
:::
