---
title: "Ghi chú"
source: content/G3-curves-and-surfaces/12-constant-curvature/notes.md
source_hash: "1f79f65f"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1839 Minding hỏi khi nào hai mặt có thể uốn lên nhau, và ông chứng minh rằng hai mặt có cùng độ cong hằng luôn uốn được lên nhau [@minding1839]. Các ví dụ của ông về mặt tròn xoay có độ cong âm hằng gồm mặt của đường tractrix, chính là mặt giả cầu của chương này (@exr:ccs-minding-source). Ông cũng hỏi liệu một mặt cầu có thể bị uốn hay không, và Liebmann trả lời câu hỏi này năm 1899 bằng định lý của @sec:ccs-liebmann [@liebmann1899] (@exr:ccs-liebmann-source).

Năm 1868 Beltrami chứng minh rằng hình học phẳng của Lobachevsky đúng trên các mặt có độ cong âm hằng, với các đường trắc địa thay cho các đường thẳng [@beltrami1868]. Ông viết mêtric trong một đĩa mà các đường trắc địa là các dây cung, tìm ra góc song song của Lobachevsky, và tìm ra diện tích $R^2(\pi - \alpha - \beta - \gamma)$ của một tam giác (@exr:ccs-beltrami-source). Ông thấy rằng mặt giả cầu chỉ mang một phần của hình học này. Điều đó cho mô hình đầu tiên trong đó tiên đề song song không đúng còn các tiên đề khác vẫn đúng. Mô hình nửa mặt phẳng của @sec:ccs-hyperbolic-plane là một phép đổi tọa độ từ đĩa của ông.

Năm 1901 Hilbert chứng minh rằng không có mặt giải tích nào có độ cong âm hằng trong không gian mà không có điểm kỳ dị [@hilbert1901]. Ông dùng lưới các đường tiệm cận và chặn trên của diện tích các tứ giác của nó, như trong @sec:ccs-hilbert. Trong cùng bài báo ông đưa ra chứng minh định lý Liebmann bằng bổ đề về $k_1$ và $k_2$ (@exr:ccs-hilbert-source). Năm 1878 Chebyshev đã nghiên cứu các lưới có các cạnh đối diện cùng độ dài, cho việc cắt vải may quần áo [@chebyshev1878]. Định lý về các mặt có độ cong trung bình hằng có một câu hỏi ngược lại. Năm 1962 Alexandrov chứng minh rằng một mặt nhúng compact có độ cong trung bình hằng là một mặt cầu [@alexandrov1962], và năm 1986 Wente tìm ra một mặt xuyến dìm có độ cong trung bình hằng [@wente1986]. Vậy giả thiết $K > 0$ của @thm:ccs-constant-mean không thể bỏ đi đối với các mặt dìm.

Năm 1964 Efimov mở rộng định lý Hilbert cho các mặt đầy đủ với $K \le -\delta < 0$ [@efimov1964]. Nash năm 1954 [@nash1954] và Kuiper năm 1955 [@kuiper1955] chứng minh rằng tình hình thay đổi đối với các ánh xạ thuộc lớp $C^1$, và năm 2012 Borrelli, Jabrane, Lazarus và Thibert đã vẽ được một mặt xuyến dẹt $C^1$ [@borrelli2012] (@exr:ccs-flat-torus-source). Năm 2025 Bobenko, Hoffmann và Sageman-Furnas xây dựng các cặp Bonnet compact [@bobenko2025].

## Đi tiếp từ đây

Cuốn sách về hình học Riemann chứng minh định lý Hopf và Rinow và định lý Hadamard và Cartan, mà chương này chỉ phát biểu, và nghiên cứu các không gian có độ cong hằng trong mọi số chiều. Mặt phẳng hyperbolic trở lại trong giải tích phức như nửa mặt phẳng trên với các ánh xạ Möbius là các phép đẳng cự của nó, và trong lý thuyết mặt Riemann, nơi phần lớn các mặt compact mang một mêtric với $K = -1$. Phương trình sine-Gordon là một ví dụ cổ điển của phương trình khả tích. Các nghiệm với nhiều kink của nó, như nghiệm của mặt Kuen trong @fig:ccs-sine-gordon, được sinh ra từ nhau bởi các phép biến đổi Bäcklund và Bianchi, và mặt hình học của chúng chính là các mặt với $K = -1$. Các nếp gợn của Nash và Kuiper là trường hợp đầu tiên của tích phân lồi, một phương pháp cho các quan hệ vi phân có nhiều nghiệm.

## Sách khác

[@docarmo2016, Sections 4-6, 5-2 and 5-11] chứng minh định lý Minding, định lý Liebmann và định lý Hilbert, với lưới tiệm cận toàn cục của @lem:ccs-global-net mà chương này chỉ phát biểu. [@docarmo2016, Sections 5-3 and 5-6] chứng minh các định lý Hopf và Rinow và định lý Hadamard. [@pressley2010, Chapter 11] trình bày mặt giả cầu và mặt phẳng hyperbolic, với các đường trắc địa và các phép đẳng cự của nó, cùng nhiều ví dụ. Mathlib có nửa mặt phẳng trên dưới tên `UpperHalfPlane`, với khoảng cách hyperbolic và tác động của $SL(2, \mathbb{R})$ bằng các phép đẳng cự [@mathlib2026]. Nó không có các mặt trong $\mathbb{R}^3$ với độ cong.
