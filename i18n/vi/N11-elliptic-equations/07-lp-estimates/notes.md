---
title: "Ghi chú"
source: content/N11-elliptic-equations/07-lp-estimates/notes.md
source_hash: "8f429f43"
translator: agent
reviewed_by: ""
---

## Lịch sử

Calderón và Zygmund chứng minh bất đẳng thức vào năm 1952 [@calderonzygmund1952]. Với hàm một biến, các kết quả như vậy đã được biết từ những năm 1920. Các chứng minh khi đó dùng hàm chỉnh hình, mà ở số chiều cao hơn thì không có các hàm này. Phép tách theo các hình lập phương dừng đã thay thế các hàm này. Bài báo xét các nhân tổng quát có độ lớn $|x|^{-n}$ với trung bình $0$ trên các mặt cầu. Các đạo hàm cấp hai của một thế vị là ứng dụng đầu tiên của nó.

Agmon, Douglis và Nirenberg chứng minh các ước lượng tới tận biên vào năm 1959, cho các phương trình có cấp chẵn bất kỳ và cho các điều kiện biên tổng quát [@agmon1959]. Phép đóng băng trong @sec:ecz-variable đi theo cùng con đường như trong lý thuyết Schauder.

John và Nirenberg chứng minh @lem:ecz-exponential vào năm 1961 [@johnnirenberg1961]. Những năm tiếp theo cho thấy rằng trong nhiều bài toán, các hàm của họ là sự thay thế đúng cho các hàm bị chặn.

Meyers tìm ra định lý của mình vào năm 1963 [@meyers1963]. Chứng minh của ông khác với chứng minh của chúng tôi (@exr:ecz-meyers-limit). Gehring chứng minh bổ đề của mình mười năm sau, trong một bài báo về các ánh xạ tựa bảo giác [@gehring1973]. Những người khác thấy rằng bổ đề này, kết hợp với bất đẳng thức Caccioppoli, cho ta định lý Meyers mà không cần nhân nào. Chứng minh này cũng dùng được cho các hệ và cho các phương trình phi tuyến, nên ngày nay nó là chứng minh thường dùng. Astala tìm ra số mũ tốt nhất trong mặt phẳng vào năm 1994 [@astala1994].

## Đi tiếp từ đây

Chương 8 dùng @thm:ecz-solvability cho tính chính quy của các hàm riêng và của các nghiệm của $-\Delta u = f(u)$. Chương 9 có cùng loại hệ số như @sec:ecz-meyers, và nó dùng @lem:ecz-exponential để chuyển từ lũy thừa dương sang lũy thừa âm. Chương 10 trở lại với nghiệm mạnh: nguyên lý cực đại của nó chỉ cần $u \in W^{2,n}$, và khi đó @cor:ecz-uniqueness đúng cho các hệ số tổng quát. Chương 12 dùng @lem:ecz-gehring cho các hệ.

## Sách khác

[@gilbargtrudinger2001, Chương 9] là tài liệu chuẩn cho nghiệm mạnh, và có các ước lượng của @sec:ecz-variable với các giả thiết chính xác. [@stein1970, Các chương I và II] nghiên cứu các toán tử này như một đối tượng riêng. [@giaquinta1983, Chương V] dành cho các bất đẳng thức Hölder ngược và cho các hệ. [@hanlin2011, Chương 3] chứng minh bổ đề của John và Nirenberg trong vài trang.

Mathlib có công thức bánh nhiều tầng và bổ đề phủ Vitali [@mathlib2026]. Vào lúc viết, chúng tôi không tìm thấy bất đẳng thức Calderón-Zygmund nào ở đó. Các hình lập phương dừng là một mục tiêu tốt để bắt đầu, vì chứng minh là một phép đệ quy trên các hình lập phương nhị phân. Lời giải của @exr:ecz-lean-cubes chứng minh ước lượng trung tâm cho các hàm bậc thang.
