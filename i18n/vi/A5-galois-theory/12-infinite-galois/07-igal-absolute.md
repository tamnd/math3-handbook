---
title: Nhóm Galois tuyệt đối
source: content/A5-galois-theory/12-infinite-galois/07-igal-absolute.md
source_hash: "64347417"
translator: agent
reviewed_by: ""
---

Mọi mở rộng Galois của một trường $K$ nằm trong một mở rộng Galois lớn nhất. Nhóm của mở rộng này gom tất cả các nhóm Galois của cuốn sách cùng một lúc, dưới dạng các nhóm thương. Mục này gọi tên nó, tính nó với các trường mà việc đó làm được, và chỉ ra các cuốn sách nghiên cứu nó trên $\mathbb{Q}$.

## Mở rộng Galois lớn nhất

Gọi $\overline{K}$ là một bao đóng đại số của $K$. Với $\mathbb{F}_p$, ta đã dựng một bao đóng như vậy trong @sec:igal-closure-fp. Với $\mathbb{Q}$, trường $\overline{\mathbb{Q}}$ các số đại số trong $\mathbb{C}$ là một bao đóng như vậy (@ex:fext-algebraic-numbers). Mọi trường $K$ đều có một bao đóng đại số (@thm:aclo-existence), và hai bao đóng đại số bất kỳ đẳng cấu với nhau trên $K$ (@thm:aclo-uniqueness).

Các phần tử của $\overline{K}$ tách được trên $K$ tạo thành một trường con $K^{\mathrm{sep}}$, gọi là bao đóng tách được (phần 3 của @cor:sepn-separable-tower). Nó chuẩn tắc trên $K$, vì các liên hợp của một phần tử tách được đều tách được. Vậy $K^{\mathrm{sep}}/K$ là Galois. Khi $K$ là trường hoàn chỉnh, chẳng hạn có đặc số 0 hoặc hữu hạn, ta có $K^{\mathrm{sep}} = \overline{K}$.

**Nhóm Galois tuyệt đối** của $K$ là $G_K = \operatorname{Gal}(K^{\mathrm{sep}}/K)$, với tôpô Krull. Mỗi mở rộng Galois hữu hạn $E$ của $K$ nhúng được vào $K^{\mathrm{sep}}$ trên $K$. Khi đó $\operatorname{Gal}(E/K)$ là thương của $G_K$ theo nhóm con chuẩn tắc mở $\operatorname{Gal}(K^{\mathrm{sep}}/E)$, theo phần 4 của @thm:igal-fundamental khi $K^{\mathrm{sep}}$ đếm được, như với $\mathbb{Q}$ và $\mathbb{F}_q$. Với $K^{\mathrm{sep}}$ không đếm được, điều này vẫn đúng khi @prop:igal-extend được chứng minh bằng bổ đề Zorn, như đã nhận xét sau mệnh đề đó. Vậy các nhóm Galois hữu hạn trên $K$ chính là các thương hữu hạn của $G_K$ theo các nhóm con chuẩn tắc mở.

## Bốn trường

Với một trường hữu hạn, câu trả lời là @thm:igal-galois-fp. Chứng minh của định lý đó vẫn đúng với $q$ thay cho $p$, nên $G_{\mathbb{F}_q} \cong \widehat{\mathbb{Z}}$, được sinh theo nghĩa tôpô bởi $x \mapsto x^q$.

Với $\mathbb{R}$, trường $\mathbb{C}$ đóng đại số theo @thm:ftgt-fta, và đại số trên $\mathbb{R}$. Vậy $\overline{\mathbb{R}} = \mathbb{C}$ và $G_{\mathbb{R}} = \operatorname{Gal}(\mathbb{C}/\mathbb{R}) \cong \mathbb{Z}/2$, sinh bởi phép liên hợp phức. Với chính $\mathbb{C}$, $G_{\mathbb{C}}$ là tầm thường.

Với $\mathbb{Q}$, chưa ai biết một mô tả đầy đủ của $G_{\mathbb{Q}} = \operatorname{Gal}(\overline{\mathbb{Q}}/\mathbb{Q})$. Trường $\overline{\mathbb{Q}}$ đếm được, nên @thm:igal-fundamental áp dụng được cho nó. Mỗi mở rộng Galois của chương này cho một thương của $G_{\mathbb{Q}}$:

- $\operatorname{Gal}(\mathbb{Q}^{\mathrm{ab}}/\mathbb{Q}) \cong \widehat{\mathbb{Z}}^\times$, theo @thm:igal-cyclotomic;
- $\operatorname{Gal}(\mathbb{Q}(\zeta_{p^\infty})/\mathbb{Q}) \cong \mathbb{Z}_p^\times$, một thương của nhóm thứ nhất;
- nhóm $(\mathbb{Z}/2)^{\mathbb{N}}$ của @prop:igal-square-roots, cũng là một thương của nhóm thứ nhất, vì $\sqrt p \in \mathbb{Q}^{\mathrm{ab}}$.

Nhóm con hoán tử của $G_{\mathbb{Q}}$ có bao đóng là $\operatorname{Gal}(\overline{\mathbb{Q}}/\mathbb{Q}^{\mathrm{ab}})$, theo định lý Kronecker-Weber. Vậy thương abel lớn nhất của $G_{\mathbb{Q}}$ theo một nhóm con chuẩn tắc đóng là $\widehat{\mathbb{Z}}^\times$. Các thương không abel là phần khó. Bài toán Galois ngược hỏi liệu mọi nhóm hữu hạn có phải là một thương của $G_{\mathbb{Q}}$ hay không, tức là nhóm Galois của một mở rộng hữu hạn nào đó của $\mathbb{Q}$. Shafarevich đã chứng minh điều này cho các nhóm giải được. Với nhiều nhóm đơn, điều này đã được biết, và trong trường hợp tổng quát, bài toán vẫn còn mở.

## Nhóm Galois tuyệt đối dẫn tới đâu

T2 Lý thuyết số đại số nghiên cứu $G_{\mathbb{Q}}$ qua các thương hữu hạn của nó. Một số nguyên tố $p$ không phân nhánh trong một mở rộng Galois hữu hạn $E$ có một phần tử Frobenius trong $\operatorname{Gal}(E/\mathbb{Q})$, là một lớp liên hợp rút gọn thành $x \mapsto x^p$ modulo $p$. Định lý Chebotarev cho biết mỗi lớp xuất hiện thường xuyên đến mức nào, và Chương 10 đã dùng nó để đoán các nhóm Galois. Lý thuyết trường lớp mô tả thương abel của $G_K$ với mọi trường số $K$, như định lý Kronecker-Weber làm với $\mathbb{Q}$. T4 Đường cong eliptic cho $G_{\mathbb{Q}}$ tác động lên các điểm cấp $\ell^k$ của một đường cong eliptic. Các điểm này tạo thành $(\mathbb{Z}/\ell^k)^2$, và giới hạn ngược theo $k$ là môđun Tate $\mathbb{Z}_\ell^2$. Vậy tác động là một đồng cấu $G_{\mathbb{Q}} \to \operatorname{GL}_2(\mathbb{Z}_\ell)$, liên tục đối với tôpô Krull. Đặc trưng chia đường tròn của @sec:igal-cyclotomic là cùng phép dựng đó cho các căn của đơn vị, với $\operatorname{GL}_1(\mathbb{Z}_\ell) = \mathbb{Z}_\ell^\times$.

::: check chk:igal-absolute
1. $G_{\mathbb{F}_9}$ là gì, và phần tử nào sinh ra nó theo nghĩa tôpô?
2. Vì sao $\operatorname{Gal}(\mathbb{Q}(\sqrt 2, \sqrt 3)/\mathbb{Q})$ là một thương của $G_{\mathbb{Q}}$? Gọi tên nhóm con chuẩn tắc mở tương ứng.
3. Các nhóm con mở của $G_{\mathbb{R}}$ là gì, và chúng cố định những trường nào?
:::
