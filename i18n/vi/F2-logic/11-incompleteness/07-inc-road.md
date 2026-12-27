---
title: Giới hạn của các định lý và con đường phía trước
source: content/F2-logic/11-incompleteness/07-inc-road.md
source_hash: "67d145e3"
translator: agent
reviewed_by: ""
---

Các định lý bất toàn thường được trích dẫn dưới những dạng mà chúng không hề khẳng định. Mục này trước hết liệt kê những điều chúng không nói. Sau đó nó rút ra thêm một hệ quả, tính không quyết định được của tính khả chứng, và liệt kê những gì F5 Tính toán được chứng minh.

## Những điều các định lý không nói

Mỗi giả thiết của @thm:inc-first đều cần thiết. @fig:inc-map đặt các lý thuyết của tập này vào chỗ của chúng.

1. Không phải mọi lý thuyết số học đều bất toàn. Số học Presburger là đầy đủ và quyết định được (@thm:pa-presburger-complete). Ngôn ngữ của nó không có phép nhân, nên nó không chứa $\mathsf{Q}$, và @thm:inc-first không áp dụng cho nó.
2. Lý thuyết $\operatorname{Th}(\mathfrak{N})$ chứa $\mathsf{Q}$ và đầy đủ (@prop:dfn-th-complete). Vậy tập tiên đề của nó không quyết định được, và không chương trình nào liệt kê được nó (@exr:inc-th-not-listable). Tính bất toàn là một tính chất của những lý thuyết mà một chương trình kiểm tra được, chứ không phải của số học.
3. Câu $G_T$ không phải “đúng nhưng không chứng minh được” theo nghĩa tuyệt đối. Nó đúng trong $\mathfrak{N}$ và không chứng minh được trong $T$. Lý thuyết $T \cup \{G_T\}$ chứng minh được nó, và lý thuyết này có câu $G_{T \cup \{G_T\}}$ riêng mà nó không quyết định được.
4. Định lý thứ hai không nói rằng tính phi mâu thuẫn của $\mathsf{PA}$ đáng ngờ. Nó nói rằng $\mathsf{PA}$ không chứng minh $\mathrm{Con}_{\mathsf{PA}}$. Các lý thuyết mạnh hơn chứng minh được nó. Lý thuyết tập hợp chứng minh rằng $\mathfrak{N}$ là một mô hình của $\mathsf{PA}$, nên theo tính đúng đắn nó chứng minh $\mathrm{Con}_{\mathsf{PA}}$. F13 Lý thuyết chứng minh chứng minh $\mathrm{Con}_{\mathsf{PA}}$ trong một lý thuyết yếu có thêm một nguyên lý, phép quy nạp dọc theo số thứ tự $\varepsilon_0$.
5. Các định lý cần một lý thuyết mà một chương trình kiểm tra được, nhưng một danh sách là đủ. Nếu một chương trình liệt kê các tiên đề $\alpha_0, \alpha_1, \dots$ của $T$, hãy thay $\alpha_n$ bằng hội của $n + 1$ bản sao của $\alpha_n$. Tập tiên đề mới có cùng các định lý, và nó quyết định được: đếm số bản sao, rồi chạy danh sách đến chỉ số đó.

::: figure fig:inc-map {fig=f2-inc-map width=0.95}
Các lý thuyết số học. Số học Presburger $\mathsf{Pr}$ là đầy đủ và quyết định được, và nó không chứa $\mathsf{Q}$. Các lý thuyết $\mathsf{Q} \subseteq \mathsf{PA} \subseteq \mathsf{PA} \cup \{\mathrm{Con}_{\mathsf{PA}}\}$ có tập tiên đề quyết định được và không đầy đủ. Lý thuyết $\operatorname{Th}(\mathfrak{N})$ chứa tất cả chúng và đầy đủ, và không chương trình nào liệt kê được nó.
:::

## Tính khả chứng không quyết định được

Lập luận đường chéo của định lý Tarski đúng với mỗi tập được biểu diễn trong $\mathsf{Q}$. Với tập các định lý của $T$, nó cho kết quả tiếp theo. Ở đây lý thuyết $T$ không cần có tập tiên đề quyết định được.

::: corollary cor:inc-church (Tính không quyết định được của tính khả chứng)
1. Cho $T$ là một lý thuyết phi mâu thuẫn trong $\mathcal{L}_A$ chứa $\mathsf{Q}$. Khi đó không chương trình nào quyết định được, với mỗi câu $\sigma$, liệu $T \vdash \sigma$ hay không.
2. Không chương trình nào quyết định được, với mỗi câu $\sigma$ của $\mathcal{L}_A$, liệu $\sigma$ có hằng đúng logic hay không.
:::

::: proof
1. Giả sử có một chương trình quyết định liệu $T \vdash \sigma$ hay không. Khi đó có một chương trình quyết định tính thuộc vào tập $D$ các số Gödel của những định lý của $T$: giải mã số đó bằng @alg:inc-decode, kiểm tra rằng nó là một câu, rồi chạy chương trình thứ nhất. Theo phần 2 của @prop:inc-representability, có một công thức $\theta(y)$ biểu diễn $D$ trong $\mathsf{Q}$. Bổ đề đường chéo, áp dụng cho $\neg \theta(y)$, cho $\sigma$ với $\mathsf{Q} \vdash \sigma \leftrightarrow \neg \theta(\overline{\ulcorner \sigma \urcorner})$. Nếu $T \vdash \sigma$, thì $\ulcorner \sigma \urcorner \in D$, nên $\mathsf{Q} \vdash \theta(\overline{\ulcorner \sigma \urcorner})$, nên $\mathsf{Q} \vdash \neg \sigma$, và $T$ mâu thuẫn. Nếu $T \nvdash \sigma$, thì $\mathsf{Q} \vdash \neg \theta(\overline{\ulcorner \sigma \urcorner})$, nên $\mathsf{Q} \vdash \sigma$, và $T \vdash \sigma$. Cả hai trường hợp đều không thể xảy ra.
2. Cho $\kappa$ là hội của tám tiên đề của $\mathsf{Q}$. Một câu $\sigma$ là một định lý của $\mathsf{Q}$ khi và chỉ khi $\vdash \kappa \to \sigma$, theo ${\to}\mathrm{I}$ và ${\to}\mathrm{E}$, và khi và chỉ khi $\kappa \to \sigma$ hằng đúng logic, theo tính đúng đắn và định lý đầy đủ (@thm:henk-completeness). Vậy một chương trình quyết định tính hằng đúng logic cũng quyết định tính khả chứng trong $\mathsf{Q}$. Lý thuyết $\mathsf{Q}$ phi mâu thuẫn, vì $\mathfrak{N} \models \mathsf{Q}$, và phần 1 áp dụng được.
:::

Phần 2 là dạng của định lý Church (@thm:henk-church) cho ngôn ngữ $\mathcal{L}_A$ [@church1936; @turing1937]. Cùng với @prop:henk-listable, nó cho thấy không chương trình nào liệt kê được các câu của $\mathcal{L}_A$ không hằng đúng logic. Phần 1 cũng cho một chứng minh thứ hai của kết luận của @cor:inc-rosser. Một lý thuyết đầy đủ có tập tiên đề liệt kê được thì quyết định được (@rem:dfn-complete-decidable), và theo phần 1, một $T$ phi mâu thuẫn chứa $\mathsf{Q}$ thì không quyết định được. Vậy một $T$ như thế không đầy đủ. Chứng minh này không chỉ ra một câu cụ thể mà $T$ không quyết định được.

## Những gì F5 chứng minh

Hai kết quả của chương này chỉ được phát biểu, không có chứng minh: định lý biểu diễn (@prop:inc-representability) và các điều kiện suy dẫn được (@prop:inc-derivability-conditions). Cả hai đều cần một định nghĩa chính xác về chương trình. F5 Tính toán được đưa ra định nghĩa đó, và @fig:inc-road cho thấy các phần khớp với nhau thế nào.

::: figure fig:inc-road {fig=f2-inc-road width=0.95}
Các kết quả của chương này. Các hộp có viền nét đứt chỉ được phát biểu ở đây, không có chứng minh. Đó là tính biểu diễn được, được chứng minh trong F5, và các điều kiện suy dẫn được, trong đó F5 chứng minh điều kiện thứ nhất. Các hộp khác được chứng minh trong chương này từ chúng, từ phép mã hóa của @sec:inc-numbering và hàm $\beta$ của @sec:inc-beta.
:::

F5 định nghĩa các hàm tính được theo nhiều cách, bằng máy và bằng đệ quy, và chứng minh rằng các định nghĩa trùng nhau. Nó chứng minh rằng một tập quyết định được khi và chỉ khi cả tập đó và phần bù của nó đều liệt kê được, và rằng tập các chương trình dừng là liệt kê được nhưng không quyết định được. Nó chứng minh @prop:inc-representability bằng hàm $\beta$ của @sec:inc-beta.

Trong các điều kiện suy dẫn được, F5 chứng minh D1. Tập đó giải thích ý tưởng của D2 và D3, còn về chứng minh của chúng thì dẫn người đọc tới tài liệu [@hilbertbernays1939; @smith2013]. Theo kế hoạch, tập F13 Lý thuyết chứng minh sẽ chứng minh cả ba điều kiện cho số học đệ quy nguyên thủy, một lý thuyết yếu hơn $\mathsf{PA}$.

F8 Lý thuyết mô hình quay lại các mô hình không chuẩn của $\mathsf{PA}$, nơi $\neg G_{\mathsf{PA}}$ đúng và phần tử chứng của $\mathrm{Prov}_{\mathsf{PA}}$ là một số không chuẩn. F13 Lý thuyết chứng minh đo sức mạnh của $\mathsf{PA}$ và chứng minh $\mathrm{Con}_{\mathsf{PA}}$ như đã mô tả ở trên.

::: check chk:inc-road
1. Số học Presburger có tập tiên đề quyết định được và phi mâu thuẫn. Giả thiết nào của @thm:inc-first không thỏa mãn với nó?
2. Cho $\mathfrak{M}$ là một mô hình của $\mathsf{PA} \cup \{\neg G_{\mathsf{PA}}\}$. Giải thích vì sao một phần tử $c$ với $\mathfrak{M} \models \mathrm{Prf}_{\mathsf{PA}}[c, \ulcorner G_{\mathsf{PA}} \urcorner]$ không phải là giá trị của một số hạng số.
3. Vì sao phần 1 của @cor:inc-church không cần tập tiên đề quyết định được, trong khi @thm:inc-first thì cần?
:::
