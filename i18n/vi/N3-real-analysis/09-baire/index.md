---
title: Định lý phạm trù Baire và các hàm không đâu khả vi
source: content/N3-real-analysis/09-baire/index.md
source_hash: "aaa5c611"
translator: agent
reviewed_by: ""
---

Năm 1872, Weierstrass trình bày trước Viện Hàn lâm Berlin một hàm liên tục không có đạo hàm tại bất kỳ điểm nào. @fig:baire-opening vẽ hàm của ông gần giá trị lớn nhất, trong ba khung, mỗi khung rộng bằng một phần ba và cao bằng một nửa khung trước. Ba hình trông giống nhau, và mỗi hình đều có góc ở mọi tỉ lệ. Vào thời đó, những hàm như vậy có vẻ kỳ lạ. Chương này chỉ ra rằng chúng mới là quy luật. Trong không gian đầy đủ $C[0, 1]$, các hàm có đạo hàm tại một điểm nào đó tạo thành một tập nhỏ.

::: figure fig:baire-opening {fig=n3-baire-opening width=1}
Hàm Weierstrass $W(x) = \sum_{k \ge 0} 2^{-k} \cos(3^k \pi x)$ gần giá trị lớn nhất $W(0) = 2$. (a) Khung $|x| \le \tfrac13$. (b) Hộp nét đứt của (a), rộng bằng một phần ba và cao bằng một nửa. (c) Hộp nét đứt của (b). Vì $W(x) = \cos \pi x + \tfrac12 W(3x)$, mỗi khung chứa một bản sao nhỏ hơn của khung trước, và đồ thị có góc ở mọi tỉ lệ.
:::

Chữ “nhỏ” cần có một nghĩa. Một tập là không đâu trù mật khi mỗi hình cầu chứa một hình cầu nhỏ hơn không giao với nó, và là tập gầy khi nó là hợp đếm được của các tập không đâu trù mật. Định lý Baire nói rằng một không gian mêtric đầy đủ không phải là tập gầy: giao đếm được của các tập mở trù mật là trù mật. Chứng minh dùng các hình cầu đóng lồng nhau của Chương 3.

Định lý có nhiều ứng dụng, và chương này đưa ra những ứng dụng đầu tiên. Một không gian đầy đủ không có điểm cô lập thì không đếm được. Tập các số hữu tỉ không phải là giao đếm được của các tập mở, nên không có hàm nào liên tục đúng tại các số hữu tỉ. Chứng minh của Weierstrass cho hàm của ông, và một lập luận răng cưa của Banach cho hàm điển hình, cho thấy các hàm không đâu khả vi tồn tại và trù mật. Một giới hạn từng điểm của các hàm liên tục, chẳng hạn một đạo hàm, thì liên tục tại hầu hết các điểm. Mục cuối chứng minh nguyên lý bị chặn đều của Banach và Steinhaus, và dùng nó để tìm một hàm liên tục có chuỗi Fourier phân kỳ tại một điểm.

## Mục tiêu

Sau chương này, bạn có thể:

- xác định một tập có là không đâu trù mật, gầy hay phần dư hay không, và viết các tập dưới dạng tập $G_\delta$ hoặc $F_\sigma$;
- chứng minh định lý phạm trù Baire bằng các hình cầu lồng nhau, và dùng các dạng của nó với các tập mở trù mật và với các phủ đóng;
- chỉ ra rằng một không gian đầy đủ không có điểm cô lập thì không đếm được, và rằng tập các số hữu tỉ không phải là một tập $G_\delta$;
- chứng minh rằng các điểm liên tục của một hàm tạo thành một tập $G_\delta$, và rằng một giới hạn từng điểm của các hàm liên tục thì liên tục trên một tập phần dư;
- chứng minh rằng hàm Weierstrass không có đạo hàm, và rằng các hàm không đâu khả vi tạo thành một tập phần dư của $C[0, 1]$;
- tính các tỉ sai phân của hàm Weierstrass và hàm Takagi ở nhiều tỉ lệ bằng một chương trình;
- chứng minh nguyên lý bị chặn đều, và dùng nó cho chuỗi Fourier.

## Kiến thức cần có

Từ Chương 2, bạn cần phần trong, bao đóng, các tập trù mật và các điểm cô lập (@def:mtop-interior, @def:mtop-closure, @def:mtop-dense, @def:mtop-isolated-point). Từ Chương 3 và 4, bạn cần định lý giao Cantor, tính đầy đủ của $C[a, b]$ và tập Cantor (@thm:cmpl-cantor-intersection, @cor:cmpl-continuous-functions, @def:cpt-cantor-set). Từ Chương 7, bạn cần các không gian Banach và các ánh xạ tuyến tính bị chặn (@def:nsp-banach-space, @def:nsp-bounded-operator). Từ N1, bạn cần hàm Thomae và hàm Takagi, tiêu chuẩn M và định lý xấp xỉ Weierstrass (@prop:cont-thomae, @thm:fs-takagi-nowhere, @thm:weierstrass-m-test, @thm:weierstrass-approximation).
