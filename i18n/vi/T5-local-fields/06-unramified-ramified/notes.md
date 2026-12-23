---
title: "Ghi chú"
source: content/T5-local-fields/06-unramified-ramified/notes.md
source_hash: "13b3c6b0"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1846, Schönemann chứng minh rằng một đa thức có dạng $(x - a)^n + pF(x)$ với $\deg F < n$ là bất khả quy nếu $p$ không phải là ước của $F(a)$ [@schonemann1846]. Bốn năm sau, Eisenstein công bố tiêu chuẩn phát biểu theo các hệ số, trong một bài báo về phép chia đường lemniscate [@eisenstein1850]. Trong cả hai bài báo, đó là một phép kiểm tra tính bất khả quy. Cuốn sách năm 1908 của Hensel trình bày chính các trường $p$-adic, cùng với các phần tử đơn trị hóa và phương trình của chúng [@hensel1908].

Năm 1966, Krasner đếm các mở rộng có bậc cho trước, bằng bổ đề của @sec:lext-krasner và độ đo của các tập đa thức Eisenstein [@krasner1966]. Năm 1978, Serre phát hiện rằng tổng có trọng số luôn bằng $n$. Ông đưa ra hai chứng minh, một chứng minh dùng thể tích của các tập đa thức và một chứng minh dùng các đại số chia [@serre1978].

Năm 2006, Jones và Roberts công bố một cơ sở dữ liệu về các mở rộng của $\mathbb{Q}_p$ có bậc nhỏ, với $e$, $f$, biệt thức và nhóm Galois của mỗi trường [@jonesroberts2006]. Danh sách trong @ex:lunr-cubic-three là một phần nhỏ của một bảng như vậy.

## Đi tiếp từ đây

Chương 7 nghiên cứu nhóm Galois của một mở rộng phân nhánh hoàn toàn khi $p$ là ước của bậc. Ở đó, hệ thức $\varphi\tau\varphi^{-1} = \tau^q$ chỉ là tầng thứ nhất. Chương 8 chứng tỏ rằng $d(L)$ là số mũ của biệt thức của $L/K$, và rằng trong trường hợp tổng quát, $\mathcal{O}_L = \mathcal{O}_K[a]$ với một phần tử $a$ nào đó. Chương 9 dựng vành $\mathcal{O}_{K_n}$ từ trường thặng dư của nó khi $K = \mathbb{Q}_p$.

Trong T6, nhóm chuẩn của $K_n$ là trường hợp đầu tiên của luật thuận nghịch địa phương. @prop:lunr-norm-units là bước mở đầu của chứng minh.

## Sách khác

[@serre1979, Các chương III và IV] trình bày các mở rộng không phân nhánh và các mở rộng hiền cùng với iđêan sai phân và các nhóm phân nhánh. [@neukirch1999, Chương II, Mục 7] trình bày các mở rộng không phân nhánh và các mở rộng hiền của các trường Hensel, không cần giả thiết rằng định giá là rời rạc. [@cassels1986, Các chương 7 và 8] trình bày các mở rộng của các trường đầy đủ và của $\mathbb{Q}_p$, với nhiều bài tập.

Mathlib có tiêu chuẩn Eisenstein cho một iđêan nguyên tố, và định lý nói rằng $\Phi_{p^n}(x + 1)$ là một đa thức Eisenstein [@mathlib2026]. Việc phân loại các mở rộng không phân nhánh là một việc còn để ngỏ cho phần Lean của bộ sách này.
