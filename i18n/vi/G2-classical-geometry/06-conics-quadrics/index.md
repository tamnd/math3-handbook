---
title: Cônic và mặt bậc hai qua các dạng toàn phương
source: content/G2-classical-geometry/06-conics-quadrics/index.md
source_hash: "c00a4e60"
translator: agent
reviewed_by: ""
---

Cầm một chiếc đèn pin chiếu vào tường. Ánh sáng lấp đầy một hình nón, và bức tường cắt hình nón theo một đường cong. Nếu bạn chiếu đèn thẳng vào tường, đường cong là một đường tròn. Nghiêng đèn đi thì đường tròn trở thành một elip. Nghiêng thêm nữa thì elip mở ra thành một parabol, rồi thành một nhánh của một hypebol. @fig:cnq-opening cho thấy bốn lát cắt.

::: figure fig:cnq-opening {fig=g2-cnq-opening width=0.95}
Một mặt nón kép bị cắt bởi bốn mặt phẳng. (a) Một mặt phẳng vuông góc với trục cho một đường tròn. (b) Một mặt phẳng nghiêng cho một elip. (c) Một mặt phẳng song song với một đường thẳng của mặt nón cho một parabol. (d) Một mặt phẳng dốc cắt cả hai nửa của mặt nón và cho hai nhánh của một hypebol.
:::

Người Hy Lạp nghiên cứu các đường cong này như những thiết diện của một mặt nón. Trong tọa độ, mỗi đường là tập không điểm của một đa thức bậc $2$ theo $x$ và $y$. Một đa thức như vậy là một dạng toàn phương theo $(x, y, 1)$, nên nó có một ma trận đối xứng $3 \times 3$. Khi đó đại số tuyến tính của A1 và A2 làm phần việc còn lại: định lý phổ tìm các trục, và ký số tìm loại. Trong không gian, cùng phương pháp đó cho mười bảy loại mặt bậc hai.

## Mục tiêu

Sau chương này bạn có thể:

- tìm tiêu điểm, đường chuẩn và tâm sai của một cônic, và chứng minh bằng các mặt cầu Dandelin rằng một mặt phẳng cắt một mặt nón theo một cônic;
- viết ma trận của một cônic, và quyết định từ định thức của nó xem cônic có là một cặp đường thẳng hay không;
- đưa một cônic về một dạng chuẩn bằng một phép đẳng cự, và tìm các trục của nó từ các bất biến;
- phân loại cônic và mặt bậc hai sai khác một ánh xạ afin bằng ký số của hai ma trận;
- tìm hai họ đường thẳng trên một mặt hyperboloid một tầng và trên một mặt yên ngựa;
- tính cônic đi qua năm điểm, và chùm cônic đi qua bốn điểm.

## Kiến thức cần có

Từ A1 bạn cần dạng toàn phương, định lý phổ và các trục chính của @sec:principal-axes (@def:quadratic-form, @thm:spectral-real, @cor:principal-axes). Từ A2 bạn cần các ma trận tương đẳng, [[signature|ký số]] và luật quán tính Sylvester (@def:form-congruent, @def:form-signature, @thm:form-sylvester). Từ Chương 5 bạn cần ánh xạ afin (@def:afg-affine-map). Từ chương trình phổ thông bạn biết [[ellipse|elip]], [[hyperbola|hypebol]] và [[parabola]] cùng với một [[focus-of-conic|tiêu điểm]] và một [[directrix|đường chuẩn]], như S24 dạy chúng.
