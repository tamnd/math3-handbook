---
title: "Môđun trên một vành đầy đủ"
source: content/T5-local-fields/04-complete-dvrs/02-lcdv-modules.md
source_hash: "8cbc1bbf"
translator: agent
reviewed_by: ""
---

Vành $\mathcal{O}_K$ là một [[discrete-valuation-ring|vành định giá rời rạc]]: các iđêan của nó là $0$ và các lũy thừa $\pi^n\mathcal{O}_K$ (@thm:dede-dvr). Nói riêng, nó là một miền iđêan chính. Trên một vành đầy đủ thuộc loại này, một câu hỏi về môđun thường có thể được trả lời modulo $\pi$.

::: lemma lem:lcdv-generators (Nâng các phần tử sinh) {lean="none: Mathlib chỉ có bổ đề Nakayama cho môđun hữu hạn sinh"}
Cho $M$ là một $\mathcal{O}_K$-môđun với $\bigcap_n \pi^nM = 0$. Cho $m_1, \dots, m_r \in M$ là các phần tử có lớp sinh ra $M/\pi M$ trên $k$. Khi đó $m_1, \dots, m_r$ sinh ra $M$. Nếu các lớp này là một cơ sở của $M/\pi M$, và $\pi m = 0$ chỉ xảy ra khi $m = 0$, thì $m_1, \dots, m_r$ là một cơ sở của $M$.
:::

::: proof
Lấy $x \in M$. Ta xây dựng các hệ số theo từng chữ số. Đặt $x_0 = x$. Nếu đã tìm được $x_j \in M$ thì có $c_{ij} \in \mathcal{O}_K$ và $x_{j + 1} \in M$ với
$$ x_j = c_{1j}m_1 + \dots + c_{rj}m_r + \pi x_{j + 1} . $$
Tổng $a_i = \sum_{j \geq 0} c_{ij}\pi^j$ hội tụ trong $\mathcal{O}_K$ vì $K$ đầy đủ. Với mỗi $n$, các tổng riêng đến $j = n - 1$ cho ta
$$ x - \sum_i a_im_i = \pi^nx_n - \sum_i \Bigl( \sum_{j \geq n} c_{ij}\pi^j \Bigr) m_i \in \pi^nM . $$ {#eq:lcdv-lifting}
Vậy vế trái nằm trong $\bigcap_n \pi^nM = 0$.

Bây giờ giả sử các lớp là một cơ sở, và giả sử $\sum a_im_i = 0$ với các hệ số không đồng thời bằng $0$. Gọi $\pi^s$ là lũy thừa cao nhất của $\pi$ chia hết mọi $a_i$, và viết $a_i = \pi^sb_i$. Khi đó $\pi^s\sum b_im_i = 0$, nên $\sum b_im_i = 0$ theo giả thiết về $\pi$. Có một $b_i$ là phần tử khả nghịch. Vậy ta có một hệ thức giữa các lớp với một hệ số khác $0$. Đây là một mâu thuẫn.
:::

Một môđun với $\bigcap_n \pi^nM = 0$ được gọi là *tách*. Ta không giả thiết rằng $M$ hữu hạn sinh. Tính chất đó là một kết luận, và ở điểm này bổ đề mạnh hơn bổ đề Nakayama.

::: pitfall pit:lcdv-generators (Cả hai giả thiết đều cần thiết)
Xét $M = K$. Khi đó $\pi M = M$, nên $M/\pi M = 0$ được sinh bởi tập rỗng, nhưng $M \neq 0$. Môđun $M$ này không tách. Bây giờ xét $\mathcal{O} = \mathbb{Z}_{(p)}$, vành các phân số có mẫu số nguyên tố cùng nhau với $p$, và $M = \mathbb{Z}_p$. Môđun $M$ này tách, và $M/pM = \mathbb{F}_p$ được sinh bởi lớp của $1$. Nhưng $1$ không sinh ra $\mathbb{Z}_p$ trên $\mathbb{Z}_{(p)}$. Vành $\mathcal{O}$ này không đầy đủ.
:::

## Các trường địa phương có đặc số 0

Áp dụng đầu tiên của ta là cho chính vành $\mathcal{O}_K$.

::: proposition prop:lcdv-over-qp (Các trường địa phương chứa $\mathbb{Q}_p$) {lean="none: chứng minh cần bao đóng của các số hữu tỉ trong một trường địa phương và cấu trúc môđun trên các số nguyên p-adic, mà thư viện này chưa phát biểu"}
Cho $K$ là một trường địa phương có đặc số $0$, và giả sử $k$ có $q = p^f$ phần tử. Khi đó bao đóng của $\mathbb{Q}$ trong $K$ là $\mathbb{Q}_p$, và $\mathcal{O}_K$ là một $\mathbb{Z}_p$-môđun tự do có hạng $e_Kf$. Nói riêng, $K$ là một mở rộng hữu hạn của $\mathbb{Q}_p$ có bậc $d = e_Kf$.
:::

::: proof
Số nguyên $p$ bằng $0$ trong $k$, nên $0 < \lvert p \rvert < 1$. Giá trị tuyệt đối của $K$ cho một giá trị tuyệt đối phi Archimedes không tầm thường trên $\mathbb{Q}$ với $\lvert p \rvert < 1$. Theo định lý Ostrowski (@thm:padl-ostrowski), nó tương đương với giá trị tuyệt đối $p$-adic. Bao đóng của $\mathbb{Q}$ trong trường đầy đủ $K$ là một bổ sung đầy đủ của $\mathbb{Q}$, nên nó là $\mathbb{Q}_p$. Bao đóng của $\mathbb{Z}$ là $\mathbb{Z}_p$, và $\mathcal{O}_K$ là một $\mathbb{Z}_p$-môđun.

Ta áp dụng bổ đề cho vành đầy đủ $\mathbb{Z}_p$, với phần tử đơn trị hóa $p$, và cho $M = \mathcal{O}_K$. Ta có $p\mathcal{O}_K = \pi^{e_K}\mathcal{O}_K$. Vậy $M$ tách, và phép nhân với $p$ là đơn ánh. Mỗi thương $\pi^i\mathcal{O}_K/\pi^{i + 1}\mathcal{O}_K$ có $q$ phần tử, nên $\mathcal{O}_K/p\mathcal{O}_K$ có $q^{e_K} = p^{e_Kf}$ phần tử. Đây là một không gian vectơ trên $\mathbb{F}_p$ có số chiều $e_Kf$. Các phần tử nâng của một cơ sở của nó là một cơ sở của $\mathcal{O}_K$ trên $\mathbb{Z}_p$.

Mỗi phần tử của $K$ là một phần tử của $\mathcal{O}_K$ chia cho một lũy thừa của $p$. Vậy cơ sở này là một cơ sở của $K$ trên $\mathbb{Q}_p$.
:::

## Các vành lớn hơn

Cho $B$ là một vành chứa $\mathcal{O}_K$, với một phần tử $\Pi$ là ước của $\pi$. Khi nào các tích của chữ số và lũy thừa của $\Pi$ mô tả được $B$?

::: proposition prop:lcdv-larger-ring (Một cơ sở từ các chữ số và các lũy thừa) {lean="none: chứng minh cần bổ đề nâng các phần tử sinh, mà thư viện này chưa phát biểu"}
Cho $B$ là một vành giao hoán chứa $\mathcal{O}_K$, sao cho $\pi$ không phải là ước của không trong $B$ và $\bigcap_n \pi^nB = 0$. Cho $\Pi \in B$ sao cho $\Pi^eB = \pi B$ với một số nguyên $e \geq 1$. Giả sử các lớp của $w_1, \dots, w_f \in B$ là một cơ sở của $B/\Pi B$ trên $k$. Khi đó $ef$ phần tử
$$ w_i\Pi^j , \qquad 1 \leq i \leq f , \quad 0 \leq j < e , $$ {#eq:lcdv-basis}
là một cơ sở của $B$ trên $\mathcal{O}_K$.
:::

::: proof
Trước hết, $\Pi$ không phải là ước của không, vì $\pi = \Pi^eb$ với một $b \in B$ nào đó. Vậy phép nhân với $\Pi^j$ cho một đẳng cấu $B/\Pi B \to \Pi^jB/\Pi^{j + 1}B$, và các lớp của $w_1\Pi^j, \dots, w_f\Pi^j$ là một cơ sở của thương này trên $k$. Dây chuyền
$$ B \supseteq \Pi B \supseteq \Pi^2B \supseteq \dots \supseteq \Pi^eB = \pi B $$
có các thương này với $j = 0, \dots, e - 1$. Vậy các lớp của mọi $w_i\Pi^j$ là một cơ sở của $B/\pi B$ trên $k$. Bây giờ ta áp dụng @lem:lcdv-generators cho $M = B$.
:::

::: example ex:lcdv-gaussian (Vành $\mathbb{Z}_2[i]$)
Xét $B = \mathbb{Z}_2[i]$ với $i^2 = -1$. Đa thức $x^2 + 1$ không có nghiệm trong $\mathbb{Z}_2$, vì $-1$ không phải là một bình phương modulo $4$. Vậy $B$ là một miền nguyên và là môđun tự do trên $\mathbb{Z}_2$ với cơ sở $1, i$. Đặt $\Pi = 1 + i$. Khi đó $\Pi^2 = 2i$, nên $\Pi^2B = 2B$ và $e = 2$. Ta có $B/\Pi B = \mathbb{Z}_2[x]/(x^2 + 1, x + 1) = \mathbb{F}_2$, nên $f = 1$. Mệnh đề lại cho ta cơ sở $1, 1 + i$. Mỗi phần tử của $B$ là một tổng $\sum_{j \geq 0} s_j\Pi^j$ với $s_j \in \{0, 1\}$, theo lập luận của @thm:lcmp-expansion. Chẳng hạn $2 = -i\Pi^2$, và $-i = 1 - \Pi$.
:::

Chương 5 áp dụng mệnh đề này cho $B = \mathcal{O}_L$ với một mở rộng hữu hạn $L$ của $K$. Từ đó suy ra $ef = [L : K]$, với $e$ là chỉ số phân nhánh và $f$ là bậc của mở rộng các trường thặng dư. Chương 5 cũng chứng tỏ rằng mỗi mở rộng hữu hạn của $\mathbb{Q}_p$ là một trường địa phương. Một số ví dụ và bài tập của ta dùng kết quả này cho các mở rộng bậc hai, nhưng không có chứng minh định lý nào dùng đến nó. Hiện giờ ta có trường hợp riêng trong @prop:lcdv-over-qp. Mỗi trường địa phương có đặc số $0$ có một cặp $(e_K, f)$ hoàn toàn xác định với $e_Kf = [K : \mathbb{Q}_p]$.

::: check chk:lcdv-modules
1. Cho $M$ là một $\mathbb{Z}_p$-môđun hữu hạn sinh với $M/pM \cong \mathbb{F}_p$. $M$ có thể là những môđun nào?
2. Chứng minh của @lem:lcdv-generators dùng tính đầy đủ của $K$ ở đâu?
3. Cho $K = \mathbb{Q}_2(i)$. Các số $e_K$, $f$ và $q$ bằng bao nhiêu?
:::
