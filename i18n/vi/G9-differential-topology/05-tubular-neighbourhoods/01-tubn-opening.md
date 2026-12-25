---
title: "Những đường cong có bề dày"
source: content/G9-differential-topology/05-tubular-neighbourhoods/01-tubn-opening.md
source_hash: "a641bcbe"
translator: agent
reviewed_by: ""
---

@fig:tubn-opening cho thấy hai dải. Dải thứ nhất có hai mép, còn dải thứ hai chỉ có một mép. Mục này chứng tỏ rằng một dải mỏng quanh một đường cong đóng không có dạng thứ ba.

## Hai dải và không hơn

Cho $C$ là một đường cong đóng trong một mặt $M$ không có biên, tức là một đa tạp con compact liên thông có số chiều $1$ và không có biên. Theo @lem:trnv-compact-tube, một lân cận của $C$ trông giống như tập $D_c\nu_C$ của các vectơ pháp tuyến ngắn, với một $c > 0$ nhỏ. [[normal-bundle|Phân thớ pháp]] $\nu_C$ là một phân thớ đường trên một đường tròn. Theo @thm:vbd-line-bundles-circle, có đúng hai phân thớ như thế sai khác một đẳng cấu, là hình trụ và dải Möbius. Độ dài $|v|$ của một vectơ pháp tuyến không đổi khi $v$ trở thành $-v$, nên các vectơ với $|v| \leq c/2$ tạo thành một hình vành khăn đóng hoặc một dải Möbius đóng, với $C$ ở giữa.

Vậy dải cần một bit thông tin, và phân thớ pháp có bit này. Ba kết quả của các chương trước cho biết cách tìm nó.

- Trong một mặt định hướng được, mỗi đường cong đóng là đường cong hai phía, và dải của nó là một hình vành khăn (@prop:mint-one-sided).
- Dải của $C$ là một dải Möbius khi và chỉ khi $C \cdot C = 1$ theo modulo $2$ (@prop:mint-one-sided).
- Nếu $C$ là một tập mức của một hàm ở gần $C$, với đạo hàm khác $0$ dọc theo $C$, thì gradient là một trường pháp tuyến không có không điểm. Vậy dải là một hình vành khăn.

::: example ex:tubn-klein-curves (Bốn đường cong trên chai Klein)
Cho $K$ là thương của $\mathbb{R}^2$ theo các ánh xạ $(x, y) \mapsto (x, y + 1)$ và $(x, y) \mapsto (x + 1, -y)$. Hãy theo dõi vectơ pháp tuyến $\partial/\partial y$ dọc theo ảnh của đường thẳng $y = 0$, từ $x = 0$ đến $x = 1$. Ánh xạ thứ hai đồng nhất $(0, 0)$ với $(1, 0)$ và biến $\partial/\partial y$ thành $-\partial/\partial y$. Vậy dải của đường cong này là một dải Möbius. Điều tương tự đúng với $y = \tfrac12$, vì $-\tfrac12$ và $\tfrac12$ được ánh xạ thứ nhất đồng nhất với nhau.

Đường thẳng $y = \tfrac14$ cần độ dài $2$ theo hướng $x$ để khép kín, vì sau độ dài $1$ nó đến $y = -\tfrac14$. Sau độ dài $2$, vectơ pháp tuyến trở lại như ban đầu, nên dải là một hình vành khăn. Đường thẳng $x = 0$ khép kín sau độ dài $1$ theo hướng $y$, và ở đó $\partial/\partial x$ trở lại chính nó. Dải của nó cũng là một hình vành khăn.
:::

## Các câu hỏi của chương này

Trong các số chiều cao hơn có nhiều phân thớ pháp hơn, còn các câu hỏi thì vẫn thế.

1. Có phải mỗi đa tạp con đều có một lân cận là một bản sao của phân thớ pháp của nó? @sec:tubn-tubes trả lời là có, kể cả với một đa tạp con không compact.
2. Hai lân cận như thế có như nhau sai khác một chuyển động của cả đa tạp không? Đây là một câu hỏi về các chuyển động, và @sec:tubn-isotopy cùng với @sec:tubn-uniqueness trả lời nó.
3. Ta có thể cắt các đa tạp dọc theo biên của các ống rồi dán các mảnh theo một cách khác không? Có thể, và kết quả được xác định tốt (@sec:tubn-gluing, @sec:tubn-discs, @sec:tubn-corners).
4. Một họ các đa tạp con rời nhau trông như thế nào? @sec:tubn-ehresmann xét các thớ của một ánh xạ.
5. Ống có thể dày đến mức nào? @sec:tubn-computing tìm một con số cho một đường cong hoặc một mặt cho trước.

Một hình vẽ trong một mặt che giấu một điều. Hai đầu của một dải khép kín có thể được nối theo hai cách, vì $\mathrm{GL}_1(\mathbb{R})$ có hai thành phần và một dải khép kín chỉ có một mối nối. Trên một mặt cầu $S^2$ với các vectơ pháp tuyến nằm trong một mặt phẳng, có vô số phân thớ có định hướng, mỗi số Euler ứng với một phân thớ (@ex:oint-clutching). Đường cong trong một mặt cho thấy hai phần tử đầu tiên của một danh sách dài.

::: check chk:tubn-opening
1. Những đường cong nào trên mặt xuyến có dải là một dải Möbius?
2. Mặt phẳng xạ ảnh chứa ảnh $C$ của đường xích đạo của $S^2$. Dải của $C$ là dải nào, và phần còn lại của mặt phẳng xạ ảnh là gì?
3. Hãy cắt dải của $C$ dọc theo $C$. Bạn được bao nhiêu mảnh trong mỗi trường hợp trong hai trường hợp?
:::
