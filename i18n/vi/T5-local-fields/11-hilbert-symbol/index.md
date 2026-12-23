---
title: 'Dạng toàn phương trên $\mathbb{Q}_p$ và ký hiệu Hilbert'
source: content/T5-local-fields/11-hilbert-symbol/index.md
source_hash: "cb5d0a5e"
translator: agent
reviewed_by: ""
---

Có ba số hữu tỉ, không phải tất cả đều bằng 0, thỏa mãn phương trình $x^2 + y^2 = 3z^2$ hay không? Nếu có thì phương trình cũng có một nghiệm như vậy trong $\mathbb{R}$ và trong mỗi trường $\mathbb{Q}_p$. Vì thế ta xét các trường này trước, và ở đó câu hỏi dễ hơn nhiều. @fig:lqfm-opening cho câu trả lời đối với bốn phương trình. Với mỗi phương trình chỉ có một vài chỗ xấu, và số chỗ xấu trong mỗi hàng đều là số chẵn.

::: figure fig:lqfm-opening {fig=t5-lqfm-opening width=0.95}
Các phương trình $x^2 + y^2 = cz^2$ với $c = 5, 3, -1, -3$. Bên trái là đường cong $x^2 + y^2 = c$ trong mặt phẳng thực, và đường cong này là tập rỗng khi $c < 0$. Một ô được tô đậm là một chỗ xấu: trong trường này phương trình chỉ có nghiệm tầm thường. Các số nguyên tố $p > 7$ không phải là chỗ xấu của phương trình nào trong bốn phương trình.
:::

Chương này trả lời câu hỏi trên một trường địa phương cho mọi dạng toàn phương có số biến bất kỳ. Công cụ chính là một ký hiệu $(a, b)$ nhận các giá trị $1$ và $-1$. Hilbert đưa ra ký hiệu này, và nó cho biết $z^2 = ax^2 + by^2$ có nghiệm không tầm thường hay không. Định lý của Chương 7 về chỉ số chuẩn làm cho ký hiệu này có tính nhân theo từng biến. Nhờ đó ta tính toán được với nó, và một công thức ngắn cho giá trị của nó trên $\mathbb{Q}_p$.

Một tích của các ký hiệu như vậy là bất biến thứ hai của một dạng toàn phương, bên cạnh biệt thức. Hạng, biệt thức và bất biến này của Hasse quyết định xem dạng có nghiệm hay không, nó biểu diễn những số nào, và nó tương đương với những dạng nào khác. Từ năm biến trở lên thì luôn có nghiệm.

## Mục tiêu

Sau chương này bạn có thể:

- tách một dạng toàn phương trên một trường thành các phần hyperbolic và một phần không có nghiệm;
- phân loại các dạng toàn phương trên một trường hữu hạn có số phần tử lẻ;
- tính bằng tay ký hiệu Hilbert của hai số trong $\mathbb{Q}_p$;
- quyết định xem một dạng toàn phương trên $\mathbb{Q}_p$ có nghiệm hay không, và tìm một nghiệm với độ chính xác cho trước;
- quyết định xem hai dạng toàn phương trên $\mathbb{Q}_p$ có tương đương hay không, và đếm các lớp;
- mô tả đại số quaternion chia duy nhất trên một trường địa phương.

## Kiến thức cần có

Từ A2, bạn cần các dạng toàn phương trên một trường và dạng chéo của chúng (@def:form-quadratic-field, @thm:form-orthogonal-basis). Từ Chương 3, bạn cần phương pháp Newton (@prop:lhen-newton), và từ Chương 4 là các lớp bình phương (@cor:lcdv-square-classes, @ex:lcdv-square-classes-two). Mục 4 dùng các chuẩn từ một mở rộng không phân nhánh và chỉ số chuẩn khi bậc là số nguyên tố (@prop:lunr-norm-units, @thm:lrmg-norm-index). Nếu chỉ đọc về $\mathbb{Q}_p$ thì với các Mục 1 đến 7, bạn không cần gì từ các Chương 4 đến 8. Các bình phương được mô tả trong @prop:padl-squares, và chứng minh trực tiếp trong @sec:lqfm-formulas thay cho phần về các chuẩn. Mục 8 dùng các đại số quaternion của A6 (@def:csa-quaternion-algebra, @prop:csa-quaternion-simple).

Một *trường địa phương* là phi Archimedes, như trong @def:lcmp-local-field. Với một trường địa phương $K$, chữ $\pi$ chỉ một phần tử đơn trị hóa, và $k$ là trường thặng dư, có $q$ phần tử. Vành định giá là $\mathcal{O}_K$, nhóm các phần tử khả nghịch là $U_K$, và định giá là $v_K$. Đặc số của mọi trường đều khác $2$, nhưng đặc số thặng dư có thể bằng $2$.
