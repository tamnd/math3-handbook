---
title: "Các bài toán trị riêng"
source: content/N11-elliptic-equations/08-eigenvalue-problems/index.md
source_hash: "f6ee621e"
translator: agent
reviewed_by: ""
---

Dán một dải chì lên một nửa mặt trống rồi gõ vào trống. Âm trầm hơn, điều đó thì rõ. Nhưng cái trống có vô số âm. Chúng có còn lập thành một danh sách tiến tới vô cực không? Có phải mỗi âm đều trầm xuống không? Và màng đứng yên ở đâu?

N9 đã trả lời các câu hỏi như vậy cho $-\Delta u = \lambda u$. Chương này trả lời chúng cho các toán tử tổng quát. Phần đầu không có gì bất ngờ: nếu toán tử đối xứng, các định lý của N7 cho ta một hệ hàm riêng đầy đủ, ngay cả khi các hệ số có bước nhảy.

::: figure fig:eei-opening {fig=n11-eei-opening width=0.95}
Cái trống hình vuông $(0, 1)^2$ với mật độ $1$ trên nửa trái và $4$ trên nửa phải. (a) Các đường mức của hàm riêng thứ nhất. Đường nét đứt ngăn cách hai nửa. (b) Lát cắt của hàm này dọc theo $y = \frac12$ (nét liền), và lát cắt $\sin \pi x$ của một cái trống đều (nét đứt). Giá trị lớn nhất dời vào nửa nặng, tới $x = 0.626$.
:::

Sau đó ta rời trường hợp đối xứng. Một giọt mực trong một dòng sông vừa loang ra vừa trôi theo dòng, và toán tử có một số hạng $b \cdot \nabla u$. Với tích phân của $uv$ làm tích vô hướng, toán tử này không đối xứng, và nói chung với mọi tích vô hướng khác cũng vậy, và phần lớn các trị riêng có thể là số phức. Nhưng một trong số chúng luôn là số thực, có hàm riêng dương, và quyết định nguyên lý cực đại có đúng hay không. Đây là chỗ nguyên lý cực đại của Chương 5 gặp các ước lượng của Chương 6.

Trong phần cuối, bản thân phương trình là phi tuyến, $-\Delta u = f(u)$. Một cực tiểu cho ta một nghiệm dương, một đồng nhất thức tích phân cho thấy một số phương trình không có nghiệm nào, và trong mặt phẳng ta chứng minh một trường hợp của một giả thuyết của De Giorgi.

## Mục tiêu

Sau chương này bạn có thể:

- so sánh các trị riêng của hai bài toán bằng công thức min-max;
- tìm trị riêng chính của một toán tử có số hạng trôi, và dùng nó để kiểm tra nguyên lý cực đại;
- đếm các miền nút của một hàm riêng, và chặn số miền nút;
- tính xem một trị riêng thay đổi thế nào khi miền dịch chuyển;
- tìm các nghiệm dương của $-\Delta u = |u|^{p-2} u$, và chứng tỏ với những $p$ nào thì không có nghiệm như vậy;
- xác định xem một nghiệm của $-\Delta u = f(u)$ có ổn định hay không.

## Kiến thức cần có

Từ các Chương 1 đến 4: giá trị biên bằng không (@prop:esb-zero-rules), tính compact (@thm:esm-rellich-kondrachov), nghiệm yếu (@def:ewk-weak-solution) và nghiệm trơn (@cor:edq-smooth). Từ Chương 5: bổ đề Hopf (@lem:emx-hopf), nguyên lý cực đại mạnh ở dạng @cor:emx-positive, và các nghiệm trên dương (@prop:emx-supersolution). Từ Chương 6: @thm:esc-solvability, @cor:esc-fredholm và @prop:esc-semilinear. Từ Chương 7: @thm:ecz-solvability. Từ N7: định lý phổ (@thm:cst-spectral), nguyên lý min-max (@thm:cst-min-max) và định lý điểm bất động Schauder (@thm:fred-schauder-fixed-point). Từ N9, Chương 7: các hàm riêng của $-\Delta$ (@thm:psv-eigenfunctions).

Chuẩn $\lVert \cdot \rVert$ không có chỉ số là chuẩn của $L^2(U)$. Mọi hàm đều nhận giá trị thực, trừ những chỗ ta nói rằng chúng nhận giá trị phức.
