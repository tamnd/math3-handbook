---
title: "Ánh xạ mômen"
source: content/G16-symplectic-geometry/05-moment-maps/index.md
source_hash: "803b3928"
translator: agent
reviewed_by: ""
---

Cắt một mặt cầu bán kính $1$ bằng hai mặt phẳng nằm ngang. Phần của mặt cầu ở giữa hai mặt phẳng là một đới cầu. Diện tích của nó chỉ phụ thuộc vào khoảng cách giữa hai mặt phẳng, và không phụ thuộc vào vị trí của chúng. Một đới cầu ở xích đạo và một đới cầu ở gần một cực có cùng diện tích nếu chúng có cùng chiều cao. Trên một mặt trụ bao quanh mặt cầu, hai mặt phẳng cắt ra một dải, cũng có diện tích đó. @fig:momt-archimedes cho thấy đới cầu, dải, và mọi độ cao như các điểm của một khoảng.

::: figure fig:momt-archimedes {fig=g16-momt-archimedes width=0.95}
(a) Một đới của mặt cầu đơn vị ở giữa hai độ cao. (b) Dải ở giữa cùng hai độ cao đó trên mặt trụ bao quanh mặt cầu. Diện tích của nó là diện tích của đới cầu. (c) Khoảng các giá trị của $H = 2\pi h$, với các giá trị thuộc về đới cầu. Độ dài của phần này là diện tích của đới cầu.
:::

Định lý cổ này là một phát biểu về một phép đối xứng. Mặt cầu quay quanh trục của nó, và chuyển động quay giữ nguyên mọi diện tích. Một chuyển động quay giữ nguyên các diện tích có một hàm Hamilton, và ở đây hàm đó là $2\pi$ nhân với độ cao. Vậy phép đối xứng đi kèm với một hàm, và các giá trị của hàm này đo diện tích. Một nhóm đối xứng lớn hơn đi kèm với nhiều hàm. Gộp lại, chúng là một ánh xạ vào một không gian vectơ, và đó là ánh xạ mômen. Hai câu hỏi dẫn dắt chương này. Khi nào một phép đối xứng có một ánh xạ như vậy? Ảnh của nó có thể trông như thế nào?

@sec:momt-opening xét mặt cầu, và @sec:momt-definition nêu định nghĩa cùng hai định lý về sự tồn tại. @sec:momt-linear tính các ánh xạ mômen của các tác động tuyến tính. Trong @sec:momt-coadjoint, nhóm tác động lên không gian đối ngẫu của đại số Lie của chính nó, và mỗi quỹ đạo ở đó là một đa tạp symplectic. @sec:momt-unitary-orbits mô tả các quỹ đạo này cho các nhóm unita, và @sec:momt-homogeneous chứng tỏ rằng chúng là các ví dụ thuần nhất duy nhất, sai khác các phép phủ. @sec:momt-obstruction trả lời câu hỏi thứ nhất bằng hai tác động không có ánh xạ như vậy. @sec:momt-image nêu các sự kiện đầu tiên về ảnh, và Chương 7 sẽ hoàn tất câu trả lời cho câu hỏi thứ hai trong trường hợp một xuyến.

## Mục tiêu

Sau chương này bạn có thể:

- tính ánh xạ mômen của một tác động tuyến tính, của một tác động được nâng và của một tác động trên một quỹ đạo đối phụ hợp;
- quyết định xem một tác động có một ánh xạ mômen hay không, và có thể làm cho ánh xạ đó đẳng biến hay không;
- tìm các quỹ đạo đối phụ hợp của một nhóm nhỏ và các dạng symplectic của chúng;
- mô tả tập các ma trận Hermite có cùng một phổ như một đa tạp symplectic, và tìm số chiều của nó;
- đọc hạng của một ánh xạ mômen từ các nhóm con ổn định, và chặn số chiều của một xuyến tác động.

## Kiến thức cần có

Từ Chương 1 ta dùng [[symplectic-complement|phần bù symplectic]] (@prop:slin-complement) và đại số Lie của $\operatorname{Sp}(2n)$ (@prop:slin-lie-algebra). Từ Chương 2 ta dùng dạng của $\mathbb{C}P^n$ (@prop:darb-fubini-study) và giá trị trung bình trên một nhóm compact (@eq:darb-mean). Từ Chương 3 ta dùng [[poisson-bracket|móc Poisson]] và móc trên không gian đối ngẫu của một đại số Lie (@thm:hflw-lie-poisson). Từ G4 ta dùng các nhóm Lie, ánh xạ mũ và các tác động trơn (@sec:lgp-actions).

Các dấu là các dấu của cả cuốn sách: $\omega_0 = \sum_i dq_i \wedge dp_i$, $\omega(X_H, \cdot) = dH$ và $\{f, g\} = \omega(X_f, X_g)$. Trên $\mathbb{C}^n$ ta viết $z = q + ip$. Xuyến là $T^n = \mathbb{R}^n/\mathbb{Z}^n$, và đại số Lie của nó là $\mathbb{R}^n$.
