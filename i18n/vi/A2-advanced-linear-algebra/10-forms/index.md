---
title: Dạng song tuyến tính và dạng toàn phương
source: content/A2-advanced-linear-algebra/10-forms/index.md
source_hash: "12bd7793"
translator: agent
reviewed_by: ""
---

Ba đường cong của @fig:form-opening là tập nghiệm của $x^2 + y^2 = 1$, của $x^2 - y^2 = 1$ và của $2xy = 1$. Mỗi vế trái là một dạng toàn phương theo $(x, y)$. Đường cong thứ hai và thứ ba có cùng hình dạng, vì $2xy = u^2 - v^2$ với $u = (x + y)/\sqrt2$ và $v = (x - y)/\sqrt2$. Đường cong thứ nhất thì khác, và không phép đổi tọa độ nào biến nó thành đường cong thứ hai. Chương này giải thích vì sao.

::: figure fig:form-opening {fig=a2-form-opening width=0.95}
Các đường mức $Q = 1$ (tô màu) và $Q = -1$ (màu đen, nét đứt) của ba dạng toàn phương. Bên trái: $x^2 + y^2$, không có đường $Q = -1$. Ở giữa: $x^2 - y^2$. Bên phải: $2xy$, chính là dạng ở giữa sau một phép quay 45 độ. Các đường màu xám: các vectơ với $Q = 0$.
:::

Trong A1, một dạng toàn phương là $x^{\mathsf T}Ax$ với một ma trận đối xứng thực $A$, và định lý phổ cho các trục chính. Ở đây ta bỏ hai trong các giả thiết này. Trường có thể là một trường bất kỳ, và các phép đổi cơ sở không cần trực giao. Một phép đổi cơ sở với ma trận $P$ thay $A$ bằng $P^{\mathsf T}AP$, không phải bằng $P^{-1}AP$. Vậy câu hỏi là những ma trận nào tương đẳng, và cái gì không đổi qua phép tương đẳng. Trên $\mathbb{R}$, câu trả lời là luật quán tính Sylvester: số các bình phương dương, âm và bằng không. Chương này cũng trình bày các dạng thay phiên, như diện tích có hướng $u_1v_2 - u_2v_1$, và các dạng Hermite của các không gian phức.

## Mục tiêu

Học xong chương này, bạn có thể:

- viết ma trận của một dạng song tuyến tính trong một cơ sở, và đổi nó thành một ma trận tương đẳng;
- tìm một cơ sở trực giao cho một dạng đối xứng bằng phép khử đối xứng;
- chuyển qua lại giữa một dạng toàn phương và dạng song tuyến tính đối xứng của nó khi $1 + 1 \neq 0$;
- tìm hạng và ký số của một dạng toàn phương thực, và dùng luật quán tính Sylvester;
- gọi tên một đường cônic hay một mặt bậc hai từ ký số của nó, và phân loại một điểm tới hạn bằng ma trận Hesse của nó;
- tìm một cơ sở symplectic cho một dạng thay phiên;
- mở rộng các sự kiện này cho các dạng Hermite.

## Kiến thức cần có

Từ A1 bạn cần [[quadratic-form|dạng toàn phương]], các ma trận [[positive-definite|xác định dương]] và [[spectral-decomposition|định lý phổ]] cho ma trận đối xứng. Từ cuốn sách này bạn cần các trường và đặc số của chúng (Chương 1), không gian đối ngẫu (Chương 3), và định lý phổ của Chương 9 cho mối liên hệ giữa ký số và các trị riêng.
