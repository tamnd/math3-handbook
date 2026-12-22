---
title: "Bó và không gian vành địa phương"
source: content/G13-schemes/01-locally-ringed-spaces/index.md
source_hash: "7d9fb339"
translator: agent
reviewed_by: ""
---

Đường thẳng $y = 0$ tiếp xúc với parabol $y = x^2$ tại gốc tọa độ, còn đường thẳng $y = 1$ cắt nó tại hai điểm. Hãy hạ đường thẳng thứ hai xuống đường thẳng thứ nhất. Hai điểm tiến lại gần nhau, và cuối cùng chỉ còn một điểm chung. Điểm này không cho bạn biết rằng đường thẳng là tiếp tuyến. Các phương trình thì có: chúng cho vành $k[x]/(x^2)$ với đường thẳng thứ nhất và $k \times k$ với đường thẳng thứ hai, nếu $1 + 1 \ne 0$ trong trường $k$. Cả hai vành đều có số chiều $2$ trên $k$ (@fig:lrs-opening).

::: figure fig:lrs-opening {fig=g13-lrs-opening width=0.95}
Parabol $y = x^2$ với các đường thẳng $y = 0$ và $y = 1$, trên một trường $k$ mà trong đó $1 + 1 \ne 0$. Trái: một điểm tiếp xúc và hai giao điểm. Phải: vành $k[x]$ của parabol và hai vành thương của nó, mỗi vành kèm theo một cơ sở trên $k$.
:::

Vậy ta muốn có một không gian với một điểm mà vành các hàm là $k[x]/(x^2)$. Hàm $x$ trên đó có giá trị $0$ tại điểm duy nhất, thế nhưng nó không phải là hàm $0$. Một không gian với các hàm là gì, khi một hàm không được xác định bởi các giá trị của nó?

Chương này trả lời qua hai bước. Một bó vành gán một vành cho mỗi tập mở, và ta học cách dựng các bó như vậy từ những mảnh nhỏ. Sau đó, một điều kiện trả lại cho ta các giá trị: mỗi thớ của bó phải có đúng một iđêan tối đại. Kết quả là một không gian vành địa phương, và các lược đồ của Chương 3 thuộc loại này.

## Mục tiêu

Sau chương này, bạn có thể:

- dựng một bó từ các giá trị của nó trên một cơ sở của các tập mở, và dán các bó dọc theo một phủ mở;
- tìm các thớ và các giá, và nói rõ ảnh trực tiếp và ảnh ngược làm gì với một dãy khớp;
- phân biệt một cấu xạ giữa các không gian vành địa phương với các cấu xạ khác giữa các không gian vành, và dán các không gian như vậy;
- dùng giá trị của một hàm, tập mở $X_f$ và các hàm lũy đẳng;
- tính các lát cắt của một bó trên một không gian hữu hạn dưới dạng hạt nhân của một ma trận.

## Kiến thức cần có

Bạn cần các [[sheaf|bó]] và các [[stalk|thớ]] của F6, Chương 12, mà @sec:g13-recall liệt kê cùng với nhãn của chúng, và các [[space-with-functions|không gian với các hàm]] của G7, Mục 12.2. Từ A6 và A7 bạn cần [[local-ring|vành địa phương]], [[ring-localization|địa phương hóa]] tại một iđêan nguyên tố và [[discrete-valuation-ring|vành định giá rời rạc]]. Từ G1 bạn cần [[topological-space|cơ sở của một tôpô]] và [[top-connected-space|không gian liên thông]].
