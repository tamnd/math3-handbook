---
title: "Ghi chú"
source: content/G14-cohomology-of-schemes/03-projective-space/notes.md
source_hash: "f4093cac"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1955, Serre đã tính các nhóm $H^q(\mathbb{P}^r, \mathcal{O}(n))$ trên một trường đóng đại số [@serre1955]. Mệnh đề 8 ở No. 65 đưa ra cơ sở gồm các đối chu trình $1/(t_0^{\beta_0} \cdots t_r^{\beta_r})$ khi $q = r$. Chứng minh của ông từ No. 62 đến No. 65 dùng các phức với các lũy thừa $t_i^k$ của các biến và một giới hạn theo $k$, rồi so sánh chúng với phức Čech. Bài báo của ông cũng bàn về các giao đầy đủ (No. 78), và chỉ ra rằng đặc trưng Euler của $\mathcal{F}(n)$ là một đa thức theo $n$ (No. 80).

Năm 1957, Grothendieck đã chứng minh rằng mỗi phân thớ vectơ chỉnh hình trên mặt cầu Riemann là một tổng trực tiếp của các phân thớ đường, và các hạng tử trực tiếp là duy nhất sai khác thứ tự [@grothendieck1957a, Théorème 2.1]. Ông nhận xét rằng chứng minh này cũng dùng được trên mọi trường đóng đại số. Hazewinkel và Martin đã đưa ra một chứng minh sơ cấp ngắn [@hazewinkelmartin1982].

Tên gọi của @thm:cpsp-bott bắt nguồn từ một bài báo của Bott về các phân thớ vectơ thuần nhất [@bott1957]. Okonek, Schneider và Spindler đã viết một cuốn sách về các phân thớ vectơ trên $\mathbb{P}^n_{\mathbb{C}}$ [@okonekschneiderspindler1980]. Tên gọi của @thm:cpsp-horrocks bắt nguồn từ một bài báo của Horrocks về các phân thớ trên phổ thủng của một vành địa phương [@horrocks1964].

## Đi tiếp từ đây

Chương 4 phủ mỗi bó mạch lạc trên $\mathbb{P}^n_A$ bằng một tổng của các bó $\mathcal{O}(-m)$. Vậy @thm:cpsp-cohomology dẫn tới các môđun hữu hạn và tới sự triệt tiêu của $H^i(\mathcal{F}(m))$ với $m$ lớn. Chương 5 mở rộng @cor:cpsp-duality cho mọi bó mạch lạc. Chương 8 giải thích bước nhảy trong @exr:cpsp-family, và Chương 10 dùng các số $h^q(\Omega^p)$.

Mathlib [@mathlib2026] có lược đồ `AlgebraicGeometry.Proj` của một đại số phân bậc và chứng minh rằng lược đồ này là riêng trên phổ của phần bậc $0$, nếu đại số đó là kiểu hữu hạn trên phần này. Trong phiên bản tháng 11 năm 2026, ta không tìm thấy các bó xoắn Serre trên lược đồ đó, đối đồng điều của chúng, dãy Euler hay @thm:cpsp-splitting.

## Sách khác

Hartshorne tính các nhóm này trong Mục III.5 [@hartshorne1977]. Dự án Stacks tính chúng trên mọi vành trong Mục 30.8 [@stacksproject2026]. Vakil cũng phân loại các đơn thức theo các vị trí có số mũ âm [@vakil2025].
