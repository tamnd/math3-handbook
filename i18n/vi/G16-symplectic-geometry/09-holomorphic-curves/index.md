---
title: "Cấu trúc hầu phức và đường cong J-chỉnh hình"
source: content/G16-symplectic-geometry/09-holomorphic-curves/index.md
source_hash: "ef237ee8"
translator: agent
reviewed_by: ""
---

Phương trình $w = z^2$ mô tả một parabol nếu $z$ và $w$ là số thực. Với $z$ và $w$ phức, nó mô tả một mặt trong $\mathbb{C}^2$, tức là trong một không gian bốn chiều thực. @fig:jhol-parabola cho thấy phần thực của $w$ trên đĩa $|z| \le 1$. Bên cạnh nó là một mặt khác có cùng đường cong biên. Mặt thứ hai có diện tích lớn hơn, và mọi mặt compact định hướng khác có biên này mà không được tạo bởi các mặt phẳng tiếp xúc phức cũng vậy. Trong chương này ta tìm ra lý do, và đó là một lý do symplectic.

::: figure fig:jhol-parabola {fig=g16-jhol-parabola width=0.95}
Độ cao là phần thực của $w$, còn phần ảo của $w$ không nhìn thấy được. (a) Mặt $w = z^2$ trên đĩa đơn vị, có diện tích $3\pi$ trong $\mathbb{C}^2$. (b) Mặt $w = z^2 + \frac45(1 - |z|^2)$. Nó có cùng đường cong biên, màu cam, và một diện tích lớn hơn.
:::

Một dạng symplectic đo diện tích của một số mặt mà không cần mêtric. Năm 1985 Gromov thấy rằng điều này đúng với một họ lớn các mặt trong mỗi đa tạp symplectic, các *đường cong chỉnh hình* [@gromov1985]. Chúng không cần tọa độ phức. Chúng chỉ cần một quy tắc quay mỗi vectơ tiếp xúc một góc vuông. Các quy tắc như vậy tồn tại trên mỗi đa tạp symplectic, và có rất nhiều quy tắc như vậy.

Ba câu hỏi dẫn dắt chương này. Vì sao một đường cong chỉnh hình có diện tích nhỏ nhất? Diện tích của nó có thể nhỏ đến mức nào nếu nó đi qua tâm của một hình cầu? Điều gì có thể hỏng trong một dãy mặt cầu chỉnh hình có diện tích bị chặn? Ta trả lời đầy đủ hai câu hỏi đầu. Câu trả lời cho câu hỏi thứ ba là một định lý của Gromov. Ta phát biểu định lý này và xem nó hoạt động trong một họ đường cônic.

@sec:jhol-opening tính diện tích của parabol theo ba cách. @sec:jhol-compatible xây dựng các quy tắc $J$ trên các đa tạp symplectic. @sec:jhol-integrable hỏi khi nào $J$ đến từ các tọa độ phức. @sec:jhol-equation định nghĩa các đường cong chỉnh hình và năng lượng của chúng. @sec:jhol-minimal chứng minh rằng chúng có diện tích nhỏ nhất, và rằng diện tích trong một hình cầu không thể nhỏ. @sec:jhol-spheres tìm mọi mặt cầu của một lớp trong hai ví dụ. @sec:jhol-bubbling chỉ ra một mặt cầu tách ra như thế nào, và @sec:jhol-moduli giải thích cách đếm các mặt cầu đi qua một điểm. Chương 10 dùng số đếm này để chứng tỏ rằng một hình cầu lớn không đặt vừa vào một hình trụ mảnh.

Một số sự kiện của lý thuyết này cần nhiều giải tích hơn những gì ta có. Ta đánh dấu mỗi sự kiện đó bằng cụm từ *được phát biểu*. Ta nêu nguồn của mỗi sự kiện mà ta dùng.

## Mục tiêu

Sau chương này bạn có thể:

- xây dựng một cấu trúc hầu phức tương thích trên một đa tạp symplectic, và mở rộng một cấu trúc như vậy từ một lân cận của một tập đóng;
- tính một số Chern thứ nhất trên một mặt cầu, và một tensor Nijenhuis;
- quyết định một ánh xạ có phải là một đường cong chỉnh hình hay không, và tính năng lượng của nó từ lớp của nó;
- chứng minh rằng một đường cong chỉnh hình có diện tích nhỏ nhất, và chặn dưới diện tích của nó trong một hình cầu;
- tìm bong bóng trong một họ mặt cầu, và nói khi nào không thể có bong bóng hình thành.

## Kiến thức cần có

Từ Chương 1 ta dùng các cấu trúc tương thích trên một không gian vectơ (@sec:slin-compatible) và chỉ số của một vòng các ma trận (@def:slin-maslov-loop). Từ Chương 2 ta dùng dạng Fubini-Study (@prop:darb-fubini-study) và đa tạp Kodaira-Thurston (@prop:darb-kodaira-thurston). Từ G4 ta dùng các định lý Stokes (@thm:stk-stokes) và Sard (@thm:pou-sard) và bậc của một ánh xạ (@def:drc-degree).

Các dấu là các dấu của cả cuốn sách. Trên $\mathbb{R}^{2n} = \mathbb{C}^n$ với $z = q + ip$, dạng là $\omega_0 = \sum_k dq_k \wedge dp_k$, và $J_0(q, p) = (-p, q)$ là phép nhân với $i$. Vậy $\omega_0(v, J_0w) = \langle v, w\rangle$, và $\omega_0(v, J_0v)$ dương với $v \ne 0$. Ma trận mà C8 gọi là $J$ là $-J_0$.
