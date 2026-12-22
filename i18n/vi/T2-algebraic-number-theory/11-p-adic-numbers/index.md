---
title: "Số p-adic: cái nhìn đầu tiên"
source: content/T2-algebraic-number-theory/11-p-adic-numbers/index.md
source_hash: "44274b41"
translator: agent
reviewed_by: ""
---

Phương trình $x^2 = 2$ có nghiệm không? Nó không có nghiệm trong $\mathbb{Q}$, và có hai nghiệm trong $\mathbb{R}$. Bây giờ hãy đặt câu hỏi đó modulo $7$, modulo $49$, modulo $343$ và cứ thế tiếp tục. Câu trả lời luôn là có. Các số $3$, $10$, $108$, $2166$ là nghiệm modulo $7$, $7^2$, $7^3$, $7^4$, và mỗi số tiếp nối số đứng trước. @fig:padl-opening cho thấy các nghiệm dưới dạng những lớp nằm trong nhau.

::: figure fig:padl-opening {fig=t2-padl-opening width=0.95}
Các nghiệm của $x^2 \equiv 2$ modulo $7$, $49$, $343$ và $2401$ bắt đầu bằng $3$. Thanh thứ nhất cho thấy các lớp modulo $7$. Mỗi thanh bên dưới cho thấy bảy lớp con của lớp tô đậm, và đúng một trong số đó chứa các nghiệm của phương trình đồng dư tiếp theo.
:::

Các lớp co lại thành một điểm, và điểm này là một số $\xi$ với $\xi^2 = 2$. Nó không phải số hữu tỉ cũng không phải số thực. Nó sống trong trường $\mathbb{Q}_7$ các số $7$-adic. Với mỗi số nguyên tố $p$ có một trường $\mathbb{Q}_p$ như vậy. Trường số thực và các trường $\mathbb{Q}_p$ là tất cả các bổ sung đầy đủ của $\mathbb{Q}$. Trong chúng, các phương trình trở nên dễ hơn, và thường thì các câu trả lời cho tất cả các trường đó cùng nhau cho câu trả lời trong $\mathbb{Q}$.

## Mục tiêu

Sau chương này, bạn có thể:

- liệt kê mọi giá trị tuyệt đối trên $\mathbb{Q}$, và chứng minh rằng danh sách là đầy đủ;
- tính toán với các số $p$-adic bằng các chữ số của chúng;
- tìm một nghiệm của một đa thức trong $\mathbb{Z}_p$ từ một xấp xỉ tốt, và nói phương pháp Newton hội tụ nhanh như thế nào;
- chặn số không điểm của một chuỗi lũy thừa $p$-adic, và dùng chặn đó để giải $x^2 + 7 = 2^n$;
- quyết định xem một đường cônic $ax^2 + by^2 + cz^2 = 0$ có điểm hữu tỉ hay không bằng cách nhìn vào $\mathbb{R}$ và hữu hạn trường $\mathbb{Q}_p$;
- liệt kê mọi giá trị tuyệt đối trên một trường số, và đọc ra các nguyên tố trên $p$ và các tích $ef$ từ một cách phân tích trên $\mathbb{Q}_p$.

## Kiến thức cần có

Từ N3, bạn cần [[p-adic-absolute-value|giá trị tuyệt đối $p$-adic]] (Chương 1), [[completion|bổ sung đầy đủ]] của một không gian mêtric cùng những sự kiện đầu tiên về $\mathbb{Q}_p$ (Chương 3), và [[compact-set|tính compact]] (Chương 4). Từ A7, bạn cần các [[discrete-valuation-ring|vành định giá rời rạc]] của Chương 10. Từ tập này, bạn cần các nguyên tố và chuẩn của các Chương 1 đến 4. Bạn cũng cần hai kết quả của Chương 8, là các phần tử khả nghịch của $\mathbb{Q}(\sqrt{-7})$ và định lý Legendre.

Trong chương này $p$ là một số nguyên tố, $v_p$ là định giá $p$-adic, và $\lvert x \rvert_p = p^{-v_p(x)}$ với $x \neq 0$. Giá trị tuyệt đối thông thường trên $\mathbb{Q}$ được viết là $\lvert x \rvert_\infty$ khi nó đứng cạnh các giá trị tuyệt đối khác.
