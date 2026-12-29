---
title: "Hai danh sách"
source: content/D13-posets-lattices-matroids/08-matroid-axioms/01-mtd-opening.md
source_hash: "6ecf0b82"
translator: agent
reviewed_by: ""
---

Ta bắt đầu với hai danh sách và một câu hỏi. Danh sách thứ nhất đến từ đại số tuyến tính, danh sách thứ hai đến từ lý thuyết đồ thị. Đặt chúng cạnh nhau, ta thấy chúng trùng nhau. Mục đích của chương là tìm ra điểm chung của hai danh sách, và lý do một danh sách lập ngẫu nhiên không có điểm chung đó.

## Năm vectơ

Lấy năm vectơ của $\mathbb{Q}^3$ trong @fig:mtd-two-lists:
$$ a = (1,0,0), \quad b = (0,1,0), \quad c = (1,1,0), \quad d = (0,0,1), \quad e = (1,1,1). $$ {#eq:mtd-five-vectors}
Những tập con nào của $\{a, b, c, d, e\}$ độc lập tuyến tính? Tập rỗng độc lập. Mỗi vectơ đứng một mình là độc lập, vì không vectơ nào bằng không. Mỗi cặp là độc lập, vì không vectơ nào là bội của một vectơ khác. Không tập bốn vectơ nào độc lập, vì không gian có số chiều 3. Còn lại mười tập ba vectơ. Có hai hệ thức:
$$ a + b = c, \qquad c + d = e . $$ {#eq:mtd-two-relations}
Vậy $\{a, b, c\}$ và $\{c, d, e\}$ phụ thuộc. Tám tập ba vectơ còn lại độc lập. Chẳng hạn, $\{a, b, d\}$ là cơ sở chính tắc, và với $\{a, b, e\}$, định thức của ba vectơ bằng $1$. Tổng cộng danh sách các tập độc lập có
$$ 1 + 5 + 10 + 8 = 24 $$
tập: mọi tập có nhiều nhất hai phần tử, và tám tập ba phần tử khác $abc$ và $cde$. Ở đây và về sau, ta viết $abd$ thay cho $\{a, b, d\}$ khi không có gì nhầm lẫn.

## Năm cạnh

Bây giờ lấy đồ thị ở bên phải của @fig:mtd-two-lists. Nó có các đỉnh $1, 2, 3, 4$ và năm cạnh:
$$ a = 12, \quad b = 13, \quad c = 23, \quad d = 24, \quad e = 34 . $$
Đó là đồ thị đầy đủ $K_4$ bỏ đi cạnh $14$. Những tập cạnh nào không chứa [[graph-cycle|chu trình]]? Một tập cạnh không có chu trình là một [[forest|rừng]]. Đồ thị có ba chu trình: tam giác $abc$ trên các đỉnh $1, 2, 3$, tam giác $cde$ trên các đỉnh $2, 3, 4$, và chu trình $abde$ độ dài 4 đi qua $1, 2, 4, 3$. Một rừng trên bốn đỉnh có nhiều nhất ba cạnh (@prop:tree-forest-edges). Vậy các rừng là các tập có nhiều nhất hai cạnh, và các tập ba cạnh không phải là một trong hai tam giác. Đó chính là danh sách 24 tập như với các vectơ.

Đây không phải là may mắn. Các vectơ được chọn cho khớp với đồ thị. Cho mỗi đỉnh $i$ tương ứng với vectơ đơn vị $u_i$ của $\mathbb{Q}^4$, và cho cạnh $ij$ với $i < j$ tương ứng với vectơ $u_j - u_i$. Khi đó một tập cạnh là một rừng khi và chỉ khi các vectơ của nó độc lập, như @sec:mtd-independence chứng minh. Năm vectơ @eq:mtd-five-vectors là một cách mã hóa ngắn hơn cho cùng khuôn mẫu đó: các hệ thức @eq:mtd-two-relations ứng với hai tam giác, và tổng của chúng $a + b + d = e$ ứng với chu trình $abde$.

## Điểm chung của hai danh sách

Cả hai danh sách đều chứa tập rỗng, và cả hai đều đóng đối với việc lấy tập con: một tập con của một tập độc lập là độc lập, và một tập con của một rừng là một rừng. Nhiều danh sách có hai tính chất này. Sau đây là một danh sách trên ba phần tử $x, y, z$ có cả hai tính chất:
$$ \{\, \emptyset, \ \{x\}, \ \{y\}, \ \{z\}, \ \{y, z\} \,\}. $$ {#eq:mtd-bad-list}
Đó là danh sách các tập cạnh không có đầu mút chung trong đường đi $y\,x\,z$ có ba cạnh, trong đó $x$ là cạnh ở giữa. Các tập này là các [[matching|cặp ghép]] của đường đi đó. Danh sách này vi phạm một luật thứ ba mà hai danh sách ở trên tuân theo. Trong danh sách @eq:mtd-bad-list, tập $\{x\}$ không thể lớn thêm: cả $y$ lẫn $z$ đều không thể thêm vào nó. Nhưng tập lớn hơn $\{y, z\}$ cũng có trong danh sách.

Với các vectơ, điều này không thể xảy ra. Nếu $I$ và $J$ độc lập và $J$ có nhiều vectơ hơn $I$, thì có một vectơ của $J$ không thuộc bao tuyến tính của $I$, và ta có thể thêm nó vào $I$. Với các rừng, điều này cũng không thể xảy ra. Một rừng có nhiều cạnh hơn thì có ít thành phần hơn (@prop:tree-forest-edges), nên có một cạnh của $J$ nối hai thành phần của $I$ và không khép một chu trình. Đó là luật thứ ba: *một tập nhỏ hơn trong danh sách luôn có thể lớn thêm bằng một phần tử của một tập lớn hơn trong danh sách*. Một danh sách có ba luật đó là một matroid. Từ này do Whitney đặt ra, và ông đã nghiên cứu hai ví dụ của mục này [@whitney1935].

Luật thứ ba có tác dụng mạnh. Trong danh sách @eq:mtd-bad-list, các tập tối đại $\{x\}$ và $\{y, z\}$ có kích thước khác nhau. Trong một matroid, mọi tập tối đại trong danh sách có cùng kích thước, như các cơ sở của một không gian vectơ. Và trong @sec:mtd-greedy ta sẽ thấy rằng luật thứ ba chính là điều mà một cách chọn tham lam cần. Gán cho các cạnh $x, y, z$ các trọng số $3, 2, 2$. Một cách chọn tham lam lấy phần tử nặng nhất $x$ trước, rồi bị kẹt với trọng số 3, nhưng cặp ghép $\{y, z\}$ có trọng số 4.

::: check chk:mtd-opening

1. Trong mười tập ba cạnh của đồ thị ở @fig:mtd-two-lists, những tập nào là cây khung? So sánh với các tập ba vectơ.
2. Thay $e = (1,1,1)$ bằng $e' = (1,0,1)$. Bây giờ những tập ba vectơ nào phụ thuộc? Tìm một đồ thị có bốn đỉnh và năm cạnh với cùng danh sách đó.
3. Chỉ ra rằng danh sách $\{\emptyset, \{x\}, \{y\}\}$ tuân theo luật thứ ba, còn danh sách $\{\emptyset, \{x\}, \{y\}, \{x, y\}, \{z\}\}$ thì không.
:::
