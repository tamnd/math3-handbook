---
title: "Ghi chú"
source: content/D14-computational-complexity/12-hardness-of-approximation/notes.md
source_hash: "748ca1b9"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1974, D. S. Johnson nghiên cứu các thuật toán xấp xỉ cho phủ tập hợp, bài toán thỏa được và các bài toán khác [@johnson1974]. Năm 1975, O. H. Ibarra và C. E. Kim đưa ra các thuật toán xấp xỉ nhanh cho bài toán cái túi [@ibarrakim1975]. Năm 1976, S. Sahni và T. Gonzalez chỉ ra, cho bài toán người du lịch và các bài toán khác, rằng tìm một nghiệm xấp xỉ cũng khó như tìm một nghiệm chính xác [@sahnigonzalez1976]. V. Chvátal mở rộng cận của quy tắc tham lam cho các tập có chi phí [@chvatal1979].

C. H. Papadimitriou và M. Yannakakis đưa ra các phép L-quy dẫn năm 1991 [@papadimitriouyannakakis1991]. U. Feige, S. Goldwasser, L. Lovász, S. Safra và M. Szegedy liên hệ việc kiểm tra chứng minh với kích thước của clique lớn nhất [@feigeetal1996]. Sau đó định lý PCP cho khoảng cách của MAX-3SAT [@arorasafra1998; @aroraetal1998]. Đối với phủ tập hợp, C. Lund và Yannakakis loại trừ thừa số $\frac{\log_2 n}{2} \approx 0.72 \ln n$ dưới một giả thiết mạnh hơn [@lundyannakakis1994], và Feige đạt tới $(1 - \varepsilon) \ln n$ [@feige1998].

M. X. Goemans và D. P. Williamson công bố mặt phẳng ngẫu nhiên năm 1995 [@goemanswilliamson1995], R. Raz công bố định lý của mình năm 1998 [@raz1998], và J. Håstad công bố các hằng số chính xác năm 2001 [@hastad2001]. S. Khot phát biểu giả thuyết trò chơi duy nhất năm 2002 [@khot2002].

## Đi tiếp từ đây

C7 có thêm các thuật toán với tỉ số được bảo đảm. A22 dùng các Mục 12.2, 12.3, 12.5, 12.8 và 12.9 cho bài toán thỏa mãn ràng buộc với các đại số hữu hạn, D16 dùng các khoảng cách đầu tiên và các hành trình trên đồ thị giãn nở, và D25 dùng giả thuyết trò chơi duy nhất.

## Sách khác

Sách [@arora2009, Chương 11 và 22] có định lý PCP, bài toán phủ nhãn và định lý Håstad. Sách [@vazirani2001] là một giáo trình về các thuật toán xấp xỉ, với một chương về các giới hạn. L. Trevisan viết một bài tổng quan về giả thuyết trò chơi duy nhất [@trevisan2012]. Chứng minh định lý PCP của I. Dinur [@dinur2007] là chủ đề của Chương 11.
