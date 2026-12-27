---
title: "Cách dùng cuốn sách này"
source: content/G16-symplectic-geometry/00-front/01-g16-how-to-use.md
source_hash: "7a6ae2df"
translator: agent
reviewed_by: ""
---

Hai hạt chuyển động trên một đường thẳng. Các lực tác dụng lên chúng đến từ một thế năng, và thế năng này có thể thay đổi theo thời gian. Trạng thái của hệ là một điểm $(q_1, p_1, q_2, p_2)$ của $\mathbb{R}^4$, gồm hai vị trí và hai động lượng. Bạn không biết chính xác trạng thái. Bạn chỉ biết rằng nó nằm trong một hình cầu bán kính 1. Hình cầu này có thể tích $\frac{\pi^2}{2} \approx 4.93$, và hình chiếu của nó lên mặt phẳng $(q_1, p_1)$ là một đĩa có diện tích $\pi \approx 3.14$.

Bạn được chọn thế năng này. Nó có thể đưa mọi trạng thái đó tới một nơi mà hạt thứ nhất được biết rõ hơn, sao cho $(q_1, p_1)$ nằm trong một đĩa bán kính .9 hay không? Diện tích của đĩa này chỉ vào khoảng 2.54. Hạt thứ hai không quan trọng, và trạng thái của nó có thể ở bất kỳ đâu. Định lý Liouville nói rằng chuyển động giữ nguyên thể tích trong $\mathbb{R}^4$. Điều đó không ngăn cản gì. Hãy nhân $q_1$ và $p_1$ với .9, rồi chia $q_2$ và $p_2$ cho .9. Ánh xạ này giữ nguyên thể tích, và nó đặt hình cầu vào đúng nơi bạn muốn.

Năm 1985 Mikhail Gromov chứng minh rằng không chuyển động nào của cơ học làm được điều này. Các trạng thái của hình cầu không bao giờ nằm gọn trong tập mọi điểm có $(q_1, p_1)$ thuộc một đĩa bán kính nhỏ hơn. Kéo hình cầu cho dài và mảnh trên đường đi cũng không giúp được gì. Bạn có thể biết $q_1$ chính xác đến đâu tùy ý, nếu bạn chấp nhận một sai số lớn của $p_1$. Bạn không thể có một đĩa nhỏ cho cả cặp.

Đó là định lý không nén được, và nó là cột mốc của cuốn sách. Định lý nói rằng các ánh xạ của cơ học giữ nguyên một thứ tinh tế hơn thể tích. Chúng giữ nguyên dạng $\omega = dq_1 \wedge dp_1 + dq_2 \wedge dp_2$, tức là tổng các diện tích có hướng của hai hình chiếu. Hình học symplectic nghiên cứu các không gian mang một dạng như vậy. Ở gần một điểm, mọi không gian đó đều trông giống nhau, nên không có độ cong nào để đo. Các khác biệt chỉ xuất hiện khi nhìn toàn cục. @fig:g16-chapter-graph cho thấy đường đi qua cuốn sách.

::: figure fig:g16-chapter-graph {fig=g16-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này, với tên ngắn, trong các khung của bốn phần. Các Chương 1, 2, 3 và 10, được tô nền, dẫn tới cột mốc. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng có thể dùng các chương mà từ đó có một đường đi theo các mũi tên tới nó. Hình chỉ vẽ các mũi tên mà không đường đi nào khác cho được. Thường chỉ cần vài mục của chương trước. Chẳng hạn, cột mốc cần một mục của Chương 3. Mũi tên từ 9 đến 10 ứng với chứng minh của chính Gromov, và Chương 10 còn có một chứng minh đầy đủ không dùng Chương 9.
:::

## Vì sao nên đọc

Hình học symplectic ra đời như ngôn ngữ của cơ học. Một chương trình theo dõi các hành tinh trong hàng triệu năm thường dùng một phương pháp mà mỗi bước là một ánh xạ symplectic. Với nhiều phương pháp khác, năng lượng trôi dần. Một phép đối xứng của một hệ cơ học làm cho hệ nhỏ đi, và cuốn sách biến điều này thành một cách dựng các không gian mới.

Chủ đề này cũng là một nơi gặp gỡ bên trong toán học. Đường chéo của các ma trận Hermite có các giá trị riêng 3, 2 và 1 lấp đầy một hình lục giác trong một mặt phẳng, và lý do là một định lý về ánh xạ mômen. Các hình dạng của một chuỗi khép kín gồm bốn thanh trong không gian tạo thành một mặt cầu có dạng diện tích, với phần lớn các bộ độ dài của các thanh. Quỹ đạo đóng, điểm bất động, các nút tiếp xúc với một trường mặt phẳng và các đường cong trong không gian phức đều có chỗ ở đây.

Khi học xong cuốn sách, bạn có thể:

- tìm dạng chuẩn của một ellipsoid dưới các ánh xạ symplectic tuyến tính, và đọc ra bề rộng của nó từ dạng đó;
- chứng minh định lý Darboux, định lý Moser và định lý lân cận Weinstein bằng cùng một phương pháp;
- quyết định đối đồng điều của một đa tạp đóng có cho phép một dạng symplectic hay không;
- quyết định một trường giữ nguyên dạng có đến từ một hàm hay không, và tính thông lượng nếu nó không đến từ một hàm;
- tính ánh xạ mômen của một phép quay, của một tác động tuyến tính và của phép liên hợp các ma trận;
- rút gọn một không gian pha bằng một phép đối xứng, và bằng cách đó dựng các không gian xạ ảnh, các đa tạp Grassmann và các không gian đa giác;
- chứng minh định lý lồi, và đọc ra thể tích cùng các điểm bất động của một đa tạp toric từ đa diện của nó;
- tìm các quỹ đạo Reeb đóng của một ellipsoid, và chứng minh rằng các cấu trúc tiếp xúc ở gần nhau thì giống nhau;
- nói một đường cong $J$-chỉnh hình là gì, vì sao diện tích của nó nhỏ nhất, và một bong bóng hình thành thế nào;
- chứng minh rằng không ánh xạ symplectic nào nén được một hình cầu vào một hình trụ mảnh hơn;
- chứng minh rằng một giới hạn đều của các ánh xạ symplectic, nếu trơn, thì là symplectic, và chặn năng lượng cần để dời một hình cầu;
- đếm các điểm bất động của một ánh xạ Hamilton của một xuyến và cho một cận dưới.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên những năm đầu cao học đã học xong G5 Tôpô đại số và C8 Cơ học cổ điển. Nó cũng dành cho người lớn tự học. Ba cuốn sách sau dùng trực tiếp cuốn sách này: một cuốn về lý thuyết Floer, một cuốn về cơ học thiên thể và một cuốn về đối xứng gương.

Bạn không cần hình học Riemann, phương trình đạo hàm riêng hay lý thuyết nhóm Lie compact. Bạn cần những phần sau của các cuốn sách trước.

- Từ G4 Đa tạp: Chương 1 đến 3 về đa tạp và tập mức, Mục 4.2 và 4.4 về phân hoạch đơn vị và định lý Sard, và Chương 5 về dòng. Tiếp theo là Mục 6.5 về các ống, và Mục 7.3, 7.5 và 7.6 về mêtric và đạo hàm Lie.
- Cũng từ G4: Chương 8 đến 10 về dạng vi phân, định lý Stokes và các nhóm de Rham. Chương 11 về các trường mặt phẳng cần cho Chương 6 và 8, và Chương 12 về nhóm Lie cần từ Chương 5 trở đi.
- Từ G5: Mục 4.2 đến 4.5 về phủ, và Mục 5.6 về các mặt đóng. Cũng cần Mục 8.2 về bậc, Mục 8.5 về đặc trưng Euler, và Chương 9 đến 11 về tích cup và tính đối ngẫu.
- Từ C8: Mục 7.3 đến 7.6 về không gian pha, và Mục 8.1 đến 8.4 về ánh xạ chính tắc và móc Poisson. Mục 5.4, 9.1 và 10.5 giúp hiểu các ví dụ.
- Từ A2 Đại số tuyến tính nâng cao: Mục 9.3, 9.6 và 9.7 về ma trận Hermite, và Mục 10.6 về dạng thay phiên.
- Từ N2, N3 và N4: định lý hàm ngược, tập compact và giới hạn đều, và sự phụ thuộc của một dòng vào điểm xuất phát.

Hãy làm bài kiểm tra @sec:g16-are-you-ready trước. Bài này mất khoảng 60 phút. Mỗi đáp án nêu tên mục dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình vẽ trên một ví dụ với các con số, và trong phần lớn các chương, một câu hỏi. Một số câu hỏi này chỉ được trả lời một phần, và văn bản nói rõ điều đó.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn sách trước mà chương dùng đến.
4. Các mục. Chúng có các định nghĩa, các định lý, phần lớn có chứng minh đầy đủ, và các ví dụ có lời giải với các con số. Một số chứng minh dài bắt đầu bằng một kế hoạch nói bằng lời. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Thuật toán. Mỗi chương có các chương trình viết bằng ngôn ngữ Go. Ví dụ là dạng chuẩn của một ellipsoid, đa diện của một đa tạp toric, và một quỹ đạo tuần hoàn tìm được như một điểm tới hạn. Các chương trình nằm trong thư mục `examples/G16` của mã nguồn cuốn sách, cùng các phép thử kiểm tra các số của văn bản.
6. Lean. Lean là một chương trình máy tính kiểm tra từng bước của một chứng minh. Thư viện Mathlib của nó có nhóm các ma trận symplectic, bao lồi và đạo hàm ngoài của một dạng trên một không gian định chuẩn. Chúng tôi không tìm thấy trong đó đa tạp symplectic, ánh xạ mômen, dạng tiếp xúc hay dung lượng nào. Vì vậy phần lớn định lý của cuốn sách này vẫn đang chờ một chứng minh trong Mathlib. Mỗi chương có một bài tập trong Lean. F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6.
7. “Tự kiểm tra” ở cuối mỗi mục, trừ Mục 7.9: các câu hỏi ngắn, có đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
9. Một bản tóm tắt.
10. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng. Bốn sao (★★★★) là các bài khó hơn, và mỗi bài như vậy lấy từ một bài báo, một cuốn sách hoặc một tập bài giảng mà nó nêu tên. Không phải chương nào cũng có bài bốn sao. Mỗi bài tập có lời giải ở cuối chương của nó.

Một số định lý được phát biểu mà không chứng minh, vì chứng minh của chúng cần các công cụ mà cuốn sách này không có. Hai trong số đó là định lý compact cho các đường cong chỉnh hình và định lý nói rằng qua mỗi điểm của một số đa tạp có một mặt cầu chỉnh hình. Với gần như mọi định lý như vậy, văn bản nêu nguồn, và trong phần lớn trường hợp, văn bản nói rằng định lý chỉ được phát biểu. Một vài kết quả dựa trên một định lý được phát biểu, chẳng hạn chứng minh của chính Gromov trong Mục 10.3 và hệ quả về các mặt trong $\mathbb{R}^4$ ở Mục 4.6. Không phải lúc nào chứng minh cũng nói rõ điều đó. Một số chứng minh cũng dùng một định lý mà một cuốn sách trước phát biểu không kèm chứng minh, chẳng hạn công thức Künneth trong Mục 7.8.

Khi văn bản nói rằng một câu hỏi còn mở, nó thường cho ngày tháng. Năm 2026 một số bản thảo tuyên bố đã trả lời các câu hỏi của lĩnh vực này. Một bản thảo năm 2026 được nêu tên cùng ngày tháng của nó, và không chứng minh nào của cuốn sách dùng nó.

Hai mục cho thấy một chương gặp một cuốn sách khác ở đâu. Chúng có chữ “Liên kết” trong tiêu đề, và chúng nằm ở cuối Chương 7 và 12. Không mục nào về sau dùng chúng.

## Cách đọc

Phần lớn cuốn sách này nói về các không gian có số chiều từ 4 trở lên, mà không ai nhìn thấy được. Ba câu hỏi sẽ giúp bạn.

1. Phát biểu nói gì trong mặt phẳng? Trong số chiều 2, một dạng symplectic là một dạng diện tích, và một ánh xạ symplectic là một ánh xạ giữ nguyên diện tích và định hướng. Hãy đọc mỗi phát biểu ở đó trước.
2. Các hình chiếu là gì? Hãy vẽ các mặt phẳng $(q_1, p_1)$ và $(q_2, p_2)$, và hỏi điều gì xảy ra trong mỗi mặt phẳng. Với một tác động của xuyến, hãy vẽ ảnh của ánh xạ mômen, có số chiều bằng một nửa.
3. Phát biểu là địa phương hay toàn cục? Nếu nó là địa phương, hãy tìm phương pháp Moser, nối hai dạng bằng một đường. Nếu nó là toàn cục, hãy tìm một quỹ đạo đóng, một điểm bất động hoặc một diện tích không thể co lại.

Một số đối tượng trở lại trong nhiều chương. Hãy thử mỗi định nghĩa mới trên chúng.

- Mặt cầu đơn vị trong $\mathbb{R}^3$ với dạng diện tích của nó. Phép quay quanh trục thẳng đứng ứng với hàm độ cao.
- Không gian $\mathbb{C}^n$ với tác động của đường tròn nhân mỗi tọa độ với cùng một số. Nó dẫn tới không gian xạ ảnh.
- Xuyến $T^2$. Một phép tịnh tiến giữ nguyên diện tích, và nó không đến từ một hàm trên xuyến.
- Ellipsoid $E(1, 2)$ trong $\mathbb{R}^4$, với các quỹ đạo đóng trên biên của nó.
- Các ma trận Hermite với một danh sách giá trị riêng cố định.
- Dạng tiếp xúc $dz - p \, dq$ trên $\mathbb{R}^3$, mà không mặt nào đi theo được các mặt phẳng của nó.

## Ký hiệu

Các dấu là các dấu của G4 và C8, và chúng giống nhau trong mọi chương. Các sách khác có các dấu khác, nên hãy so sánh trước khi chép một công thức.

Các tọa độ của $\mathbb{R}^{2n}$ là $q_1, \ldots, q_n, p_1, \ldots, p_n$. Dạng chuẩn tắc là $\omega_0 = \sum dq_i \wedge dp_i = -d\lambda$ với $\lambda = \sum p_i \, dq_i$. Trường Hamilton $X_H$ của một hàm $H$ được cho bởi $\omega(X_H, \cdot) = dH$. Từ đó có các phương trình Hamilton $q' = \frac{\partial H}{\partial p}$ và $p' = -\frac{\partial H}{\partial q}$. Móc Poisson là $\{f, g\} = \omega(X_f, X_g)$.

Ta viết $z_j = q_j + i p_j$, và $J_0$ là phép nhân với $i$. Vậy $J_0(q, p) = (-p, q)$ và $\omega_0(v, w) = \langle J_0 v, w \rangle$. Ma trận mà C8 gọi là $J$ chính là $-J_0$. Dòng của hàm $\pi \lvert z \rvert^2$ quay mặt phẳng theo chiều kim đồng hồ, một vòng trong mỗi đơn vị thời gian.

Mọi tác dụng và mọi dung lượng đều là diện tích. Hình cầu mở bán kính $r$ là $B^{2n}(r)$, và hình trụ $Z(R)$ là tập mọi điểm của $\mathbb{R}^{2n}$ với $q_1^2 + p_1^2 < R^2$. Ellipsoid $E(a_1, \ldots, a_n)$ là tập có $\sum \frac{\pi \lvert z_j \rvert^2}{a_j} < 1$. Giao của nó với mặt phẳng của $z_j$ là một đĩa có diện tích $a_j$. Vậy $B^{2n}(r)$ là ellipsoid với mọi $a_j = \pi r^2$.

Một ánh xạ mômen $\mu$ thỏa mãn $d\langle \mu, \xi \rangle = \omega(\xi_M, \cdot)$, trong đó $\xi_M$ là trường của phần tử $\xi$ của đại số Lie. Xuyến $T^n$ là $\mathbb{R}^n/\mathbb{Z}^n$, và ánh xạ mômen của nó trên $\mathbb{C}^n$ là $\mu(z) = (\pi \lvert z_1 \rvert^2, \ldots, \pi \lvert z_n \rvert^2)$. Các đa tạp và các ánh xạ là trơn, trừ khi văn bản nói khác. Một tham chiếu như “G4, Mục 8.5” chỉ tới một mục của G4.

## Bốn phần

Phần I, Chương 1 đến 4, là lý thuyết địa phương. Chương 1 là đại số tuyến tính, và nó đã có một dạng tuyến tính của cột mốc. Chương 2 chứng minh rằng mọi đa tạp symplectic có cùng số chiều trông giống nhau ở gần một điểm. Chương 3 nghiên cứu các dòng giữ nguyên dạng, và tách những dòng đến từ một hàm khỏi các dòng còn lại. Chương 4 xét các đa tạp con có một nửa số chiều mà trên đó dạng bằng không, như các xuyến mức của C8.

Phần II, Chương 5 đến 7, nói về tính đối xứng. Một nhóm tác động cho một ánh xạ mômen, và động lượng cùng mômen động lượng là các ví dụ. Trong Chương 6, ánh xạ mômen làm cho một đa tạp nhỏ đi, và nhiều không gian quen biết xuất hiện theo cách này. Trong Chương 7 nhóm là một xuyến, và ảnh của ánh xạ mômen là một đa diện lồi. Nếu xuyến lớn nhất có thể, đa diện xác định đa tạp.

Phần III, Chương 8 và 9, có hai công cụ đi xa hơn. Chương 8 xét các dạng tiếp xúc, bạn đồng hành của các dạng symplectic trong các số chiều lẻ, cùng các quỹ đạo đóng của chúng. Chương 9 xét các ánh xạ từ các mặt mà chỉnh hình đối với một cấu trúc hầu phức, và chứng minh rằng diện tích của chúng không thể nhỏ.

Phần IV, Chương 10 đến 12, nói về tính cứng. Chương 10 chứng minh cột mốc hai lần, một lần với một định lý về các mặt cầu chỉ được phát biểu, và một lần với mọi bước. Chương 11 biến cột mốc thành một cách đo các tập và các ánh xạ. Trong Chương 12, một ánh xạ Hamilton của một xuyến có số chiều $2n$ có ít nhất $2n + 1$ điểm bất động. Chương cuối dừng lại trước cửa của lý thuyết Floer.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Mỗi lộ trình chứa mọi mục mà các định nghĩa và các chứng minh của các mục của nó dùng đến, và chương trình của @fig:g16-chapter-graph kiểm tra điều này theo từng mục. Một số mục cũng phát biểu một kết quả ở ngoài lộ trình, hoặc nêu tên một kết quả để so sánh. Ở đó chỉ cần đọc phát biểu. Mục đầu tiên của mỗi chương là câu hỏi mở đầu của nó, và nó ngắn, nên hãy đọc cả mục này.

- Cột mốc: Mục 1.2 đến 1.4, 1.7, 1.8, 2.2, 2.4, 2.5, 2.8 và 3.2. Rồi đọc Mục 10.2 và 10.4 đến 10.8.
- Chứng minh của chính Gromov: Mục 1.2 đến 1.5, 1.7, 1.8, 2.2, 9.2, 9.4 đến 9.8, 10.2 và 10.3.
- Tính đối xứng: Mục 1.2 đến 1.4, 2.2, 2.4, 2.5, 2.7, 3.2, 3.5, 3.7, 4.2 và 4.3. Rồi đọc Mục 5.2 đến 5.8, 6.2 và 6.4 đến 6.8.
- Đa tạp toric: Mục 1.2 đến 1.4, 2.2, 2.4, 2.5, 2.7, 3.2, 3.3, 3.5 và 3.7. Rồi đọc Mục 5.2 đến 5.5, 5.8, 6.2, 6.4, 6.8 và 7.2 đến 7.8.
- Hình học tiếp xúc: Mục 1.2 đến 1.4, 2.2, 2.4, 2.5, 2.7, 3.2, 3.6 và 4.2 đến 4.4. Rồi đọc Mục 6.2 và 8.2 đến 8.8.
- Cơ học: Mục 1.2 đến 1.5, 2.2, 2.4, 2.5, 2.7, 3.2, 3.3, 3.5 đến 3.8 và 4.2 đến 4.4. Rồi đọc Mục 5.2 đến 5.5, 5.8, 6.2, 6.4, 6.5, 8.2, 8.3, 8.5 và 8.8.
- Điểm bất động: Mục 1.2 đến 1.4, 2.2, 2.4, 2.5, 2.7, 3.2 đến 3.4 và 4.2 đến 4.5. Rồi đọc Mục 12.2 đến 12.8.
- Dung lượng: Mục 1.2 đến 1.4, 1.7 đến 1.9, 2.2, 2.4, 2.5, 2.8, 3.2, 3.3 và 3.6. Rồi đọc Mục 6.2, 8.2, 8.3, 10.2, 10.4 đến 10.8 và 11.2 đến 11.9.
- Một khóa học một học kỳ: Mục 1.2 đến 1.4, 1.7, 1.8, 2.2 đến 2.8 và 3.2 đến 3.7. Rồi đọc Mục 4.2 đến 4.4, 5.2 đến 5.5, 5.8, 6.2, 6.4 và 6.5. Cuối cùng là Mục 7.2 đến 7.5, 8.2 đến 8.5, 10.2, 10.4 đến 10.8 và 11.2.
- Đường tới lý thuyết Floer: Mục 1.2 đến 1.8, 2.2, 2.4, 2.5, 2.7, 2.8, 3.2 đến 3.4 và 3.6. Rồi đọc Mục 4.2 đến 4.5, 4.7, 4.8, 6.2, 8.2, 8.3, 9.2, 9.4 và 9.6 đến 9.8. Cuối cùng là Mục 10.2, 10.4 đến 10.8, 11.2, 11.6, 11.7, 12.2 đến 12.5, 12.7 và 12.8.
- Đường tới hình học phức: Mục 1.2 đến 1.5, 2.2 đến 2.5, 2.7, 3.2, 3.3, 3.5 và 3.7. Rồi đọc Mục 4.2, 4.3, 5.2 đến 5.5, 5.8, 6.2, 6.4, 6.5 và 6.8. Cuối cùng là Mục 7.2 đến 7.4, 7.6 đến 7.8, 9.2 đến 9.4 và 9.6.
