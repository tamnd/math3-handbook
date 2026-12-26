---
title: "Forcing lặp và tiên đề Martin"
source: content/F9-forcing/09-martins-axiom/index.md
source_hash: "8cb85265"
translator: agent
reviewed_by: ""
---

Một tập đếm được các số thực có độ đo không. Cả đường thẳng thì không như vậy. Nếu CH sai, thì có những tập số thực nằm giữa hai trường hợp này, với $\aleph_1$ phần tử. Một tập như vậy có nhất thiết phải có độ đo không hay không? Trong một số mô hình của ZFC, câu trả lời là có, trong những mô hình khác, câu trả lời là không. Chương này nghiên cứu một tiên đề trả lời câu hỏi này và nhiều câu hỏi giống như vậy, luôn theo cùng một hướng: các tập nhỏ không đếm được có tính chất giống như các tập đếm được. Một tiên đề như vậy đến từ đâu, và làm sao ta biết rằng dùng nó là an toàn?

::: figure fig:itma-opening {fig=f9-itma-opening width=0.95}
Các lực lượng từ $\aleph_0$ đến $2^{\aleph_0}$. Đối với các tập đếm được và đối với các tập có lực lượng của đường thẳng, các câu trả lời là những định lý. Đối với các lực lượng ở giữa, ZFC không quyết định ba câu hỏi, và tiên đề Martin cho câu trả lời giống như trong trường hợp đếm được.
:::

Trong @fig:itma-opening, đầu bên trái đã được biết từ giải tích. Tiên đề chuyển các kết quả này sang bên phải, cho đến gần lực lượng của đường thẳng, nhưng không đến chính lực lượng đó. Đây là một phát biểu về các poset: luôn có một bộ lọc gặp đếm được tập trù mật cho trước, và bây giờ ta đòi hỏi những bộ lọc gặp nhiều tập hơn.

Mục 9.1 gặp một câu hỏi về $\aleph_1$ số thực và tìm thấy tiên đề trong câu trả lời. Mục 9.2 phát biểu tiên đề Martin, viết tắt là MA, và tìm các giới hạn của tiên đề này. Mục 9.3 áp dụng tiên đề cho các hợp của những tập số thực nhỏ. Mục 9.4 áp dụng tiên đề cho các đường thẳng Suslin, cho các tích của poset và cho các lũy thừa của bản số. Tất cả những điều đó là toán học trong ZFC với thêm một giả thiết. Sau đó ta xây dựng một mô hình mà trong đó giả thiết này đúng. Mục 9.5 cưỡng bức hai lần liên tiếp, và Mục 9.6 cưỡng bức bao nhiêu lần tùy ý. Trong Mục 9.7, mỗi poset nhỏ đều đến lượt của mình, và từ đó ta được MA cùng với phủ định của CH. Vậy giả thuyết Suslin độc lập với ZFC. Mục 9.8 nghiên cứu bốn bản số nằm giữa $\aleph_0$ và continuum, và hai tiên đề mạnh hơn. Trong Mục 9.9, một chương trình lập kế hoạch cho các lượt. Mục cuối cùng là một mối liên hệ với đại số.

## Mục tiêu

Sau chương này bạn có thể:

- phát biểu tiên đề Martin, và nói vì sao tiên đề này chỉ nói về các poset có điều kiện xích đếm được và về ít hơn $2^{\aleph_0}$ tập trù mật;
- chuyển một câu hỏi về những tập số thực nhỏ thành một poset với các tập trù mật, và chứng minh rằng poset này có điều kiện xích đếm được;
- mã hóa mỗi tập con của một tập nhỏ bằng một số thực, và suy ra $2^{\aleph_1} = 2^{\aleph_0}$;
- chứng minh rằng không có đường thẳng Suslin nào nếu MA đúng và CH sai;
- cưỡng bức với một tên của một poset, và tách một bộ lọc generic thành hai bước của nó;
- định nghĩa một phép lặp với giá hữu hạn, và chứng minh rằng phép lặp này giữ điều kiện xích đếm được;
- lập kế hoạch cho một phép lặp xử lý mỗi poset nhỏ, và chứng minh rằng MA cùng với phủ định của CH là phi mâu thuẫn nếu ZFC phi mâu thuẫn;
- sắp thứ tự các bản số $\mathfrak{p}$, $\mathfrak{t}$, $\mathfrak{b}$ và $\mathfrak{d}$.

## Kiến thức cần có

Các mục từ 9.2 đến 9.4 dùng các poset, các tập trù mật và các bộ lọc (@def:fpos-poset, @def:fpos-dense, @def:fpos-generic) và điều kiện xích đếm được (@def:cnch-ccc). Mục 9.4 còn cần các cây của @sec:gchl-suslin và các tích của poset (@def:pcar-product). Từ Mục 9.5 trở đi, bạn cần các tên và định lý forcing (@thm:fnam-truth, @thm:fnam-definability), các tên đẹp (@prop:fnam-nice-names), và định lý nói rằng các poset có điều kiện xích đếm được bảo toàn các bản số (@thm:cnch-ccc-cardinals). Mục 9.8 dùng các poset thích đáng (@def:pcar-proper) chỉ cho hai định nghĩa. Từ F3, bạn cần các bản số và độ đồng cuối (@thm:crd-hessenberg, @cor:cof-cof-power). Từ N3, bạn cần các tập gầy (@def:baire-meagre) và các tập có độ đo không (@def:leb-measure-zero).
