---
title: "Số học bị chặn và thời gian đa thức"
source: content/F13-proof-theory/09-bounded-arithmetic/index.md
source_hash: "431cc4f5"
translator: agent
reviewed_by: ""
---

Hãy lấy một số có năm chữ số, chẳng hạn 99999, và nhân nó với chính nó bằng bút chì. Việc này mất vài phút, và kết quả, 9999800001, có mười chữ số. Bây giờ một người bạn hỏi bạn số $2^{99999}$. Số này có 30103 chữ số và chiếm khoảng mười trang giấy.

Một chương trình cũng ở vào hoàn cảnh giống như bạn. Nó nhận các chữ số của $x$ và phải viết ra các chữ số của một câu trả lời. Nếu câu trả lời dài hơn câu hỏi rất nhiều thì không sự khéo léo nào giúp được: chương trình không thể nhanh, vì riêng việc viết đã mất quá nhiều thời gian.

@fig:barm-opening cho thấy độ dài của bốn số được tạo ra từ cùng một số $x$. Ba số đầu có thể viết ra được. Số cuối nằm ngoài tầm với khi $x$ lớn.

::: figure fig:barm-opening {fig=f13-barm-opening width=0.9}
Bốn số có bao nhiêu chữ số nhị phân, nếu $x$ có giá trị 99? Thanh của $x \cdot x$ dài gấp đôi thanh của $x$. Thanh của $x \mathbin{\#} x$ dài bằng bình phương của độ dài của $x$, cộng thêm một. Thanh của $2^x$ dài bằng chính số $x$, cộng thêm một.
:::

Trong Chương 8, một chứng minh có phép quy nạp đã trở thành một chương trình. Đó là một chương trình đệ quy nguyên thủy, và một chương trình như vậy có thể chạy lâu hơn thời gian tồn tại của bất kỳ máy tính nào. Trong chương này, ta tìm một lý thuyết mà các chứng minh của nó cho những chương trình *nhanh*. Từ “nhanh” có một nghĩa chính xác trong lý thuyết tính toán: số bước không vượt quá một đa thức theo số chữ số của đầu vào.

Vậy ta phải giữ cho hai thứ được nhỏ: các số và các phép quy nạp. Một phép quy nạp từ 0 đến $x$ có $x$ bước, và như thế là quá nhiều. Một phép quy nạp mà mỗi bước thêm một chữ số thì chỉ có số bước bằng số chữ số của $x$. S. Buss đã phát hiện ra rằng chỉ một thay đổi này là đủ. Từ một chứng minh dùng phép quy nạp ngắn, cho một mệnh đề có dạng thích hợp, ta đọc ra được một chương trình chạy trong thời gian đa thức. Và mỗi chương trình như vậy đều đến từ một chứng minh.

Điều này nối các chứng minh với câu hỏi liệu P có bằng NP hay không. Chương này không trả lời câu hỏi đó. Nó cho thấy một loại chứng minh sẽ dẫn đến điều gì.

@sec:barm-parikh chỉ ra rằng một lý thuyết mà các ký hiệu của nó chỉ tạo ra những số ngắn thì không thể chứng minh rằng $2^x$ tồn tại. @sec:barm-smash thêm một ký hiệu cho những số có độ dài thích hợp, và @sec:barm-cobham mô tả các hàm nhanh mà không cần đến máy. @sec:barm-formulas và @sec:barm-theories thiết lập các công thức và các lý thuyết. @sec:barm-witnessing chứng minh định lý chính, và @sec:barm-complexity so sánh các lý thuyết ấy với P và NP.

## Mục tiêu

Sau chương này bạn có thể:

- ước lượng giá trị của một hạng thức có thể dài bao nhiêu, và dùng ước lượng này để chỉ ra rằng một lý thuyết không chứng minh được một hàm là toàn phần;
- định nghĩa một hàm bằng đệ quy theo các chữ số với một cận, và đếm số bước của hàm ấy;
- viết một điều kiện có nhân chứng ngắn thành một công thức với một lượng từ bị chặn, và tìm tập thuộc NP mà công thức ấy định nghĩa;
- biến một phép quy nạp thông thường thành một phép quy nạp đa thức, và nói cái giá phải trả là gì;
- đọc ra một chương trình nhanh từ một chứng minh dùng quy nạp đa thức;
- nói điều gì đã biết và điều gì còn mở về các lý thuyết của Buss và hệ phân cấp đa thức.

## Kiến thức cần có

Từ F2 bạn cần các công thức bị chặn và định lý compact (@def:pa-delta-zero, @thm:lsk-compactness). Từ F5 bạn cần thời gian của một máy và các lớp P và NP (@def:pnp-time, @def:pnp-time-class, @def:pnp-np). Từ Chương 8 bạn cần lý thuyết $\mathsf{I}\Sigma_0$ (@def:frag-sigma-induction), và riêng cho @sec:barm-witnessing còn cần @thm:frag-free-cut và chứng minh của @lem:frag-witnessing.

Nếu bạn muốn đến định lý chính càng sớm càng tốt, hãy đọc các mục từ 9.3 đến 9.7. Các chứng minh trong những mục này không dùng Mục 9.2.
