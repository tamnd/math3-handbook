---
title: "Ghi chú"
source: content/N11-elliptic-equations/10-krylov-safonov/notes.md
source_hash: "0a349c0f"
translator: agent
reviewed_by: ""
---

## Lịch sử

Alexandrov, Bakelman và Pucci tìm ra nguyên lý cực đại của @sec:eks-abp vào khoảng năm 1960, mỗi người theo con đường riêng [@aleksandrov1963; @bakelman1961; @pucci1966]. Alexandrov đi từ hình học của các mặt lồi. Ở đó, diện tích của tập các pháp tuyến của một mặt là một số đo độ cong của nó, và @eq:eks-slopes là ý tưởng này cho một đồ thị. Nhiều tác giả gọi định lý này bằng các chữ cái đầu ABP.

Trong mặt phẳng, các ước lượng với hệ số đo được và bị chặn đã được biết từ sớm hơn nhiều. Năm 1953, Nirenberg dùng chúng cho các phương trình phi tuyến [@nirenberg1953b]. Năm 1956, Cordes xét trường hợp nhiều biến hơn với một điều kiện về các giá trị riêng [@cordes1956], và @exr:eks-plane trình bày phương pháp của ông trong mặt phẳng. Sau khi De Giorgi, Nash và Moser giải quyết xong dạng divergence, dạng còn lại vẫn để ngỏ trong khoảng hai mươi năm.

Krylov và Safonov lấp khoảng trống này năm 1979, bằng một định lý về các đường đi ngẫu nhiên: một quá trình khuếch tán chạm vào mỗi tập có độ đo dương với xác suất dương [@krylovsafonov1979]. Một năm sau, họ công bố bất đẳng thức Harnack và ước lượng Hölder cho các phương trình parabolic với một chứng minh giải tích [@krylovsafonov1980]. Năm 1982, Evans và Krylov, độc lập với nhau, dùng các kết quả này cho các đạo hàm cấp hai trong các phương trình lồi [@evans1982; @krylov1983]. Chứng minh trong chương này, với một hàm chắn, tập tiếp xúc và các hình lập phương nhị phân, có dạng mà Caffarelli đã đưa ra. Cuốn sách ông viết cùng Cabré cho thấy chứng minh này cũng dùng được cho các nghiệm nhớt [@caffarellicabre1995].

Hai ví dụ cho thấy các giới hạn của lý thuyết. Năm 1997, Nadirashvili chứng tỏ rằng phép xấp xỉ bằng các ma trận trơn có thể dẫn tới hai giới hạn khác nhau [@nadirashvili1997]. Cùng với Vlăduţ, ông tìm được các nghiệm của $F(D^2 u) = 0$ theo năm biến không thuộc lớp $C^2$ [@nadirashvilivladut2013]. Lược đồ của @sec:eks-computing bắt nguồn từ Motzkin và Wasow [@motzkinwasow1952].

## Đi tiếp từ đây

Chương 11 lại dùng bước @eq:eks-difference: hiệu của hai nghiệm của một phương trình tựa tuyến tính là nghiệm của một phương trình tuyến tính. Các phương trình ở đó có dạng divergence, nên Chương 9 cho ước lượng Hölder của gradient. Chương 12 cho thấy các hệ phương trình không có định lý như vậy.

N17 nghiên cứu các nghiệm nhớt. N32 chứng minh định lý Evans và Krylov và xét các phương trình parabolic. P6 xây dựng các quá trình khuếch tán ứng với $A$, và ở đó nguyên lý cực đại Alexandrov trở thành một ước lượng cho thời gian mà một đường đi ở trong một tập.

## Sách khác

[@gilbargtrudinger2001, Chương 9] có nguyên lý cực đại với các hệ số cấp thấp không bị chặn, các nghiệm mạnh, và các ước lượng của Krylov và Safonov cho tới biên. Chương 17 của cuốn đó xét các phương trình phi tuyến hoàn toàn. [@caffarellicabre1995] là một cuốn sách ngắn về nội dung của @sec:eks-nonlinear, và nó bắt đầu bằng các công cụ của chương này. [@hanlin2011] có một chương về các nghiệm nhớt với một chứng minh bất đẳng thức Harnack gần với chứng minh của chúng tôi.

Mathlib có phép đổi biến cho các ánh xạ đơn ánh và bất đẳng thức giữa trung bình nhân và trung bình cộng [@mathlib2026]. Vào lúc viết, chúng tôi không tìm thấy ở đó nguyên lý cực đại Alexandrov, cũng không tìm thấy định lý Krylov-Safonov. Bước @eq:eks-det-trace cho các ma trận $2 \times 2$ là @exr:eks-lean-means.
