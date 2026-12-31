---
title: "Toán học bằng tiếng Ả Rập: al-Khwarizmi, các phương trình bậc ba của Khayyam và al-Kashi"
source: content/F12-history-of-mathematics/06-mathematics-in-arabic/index.md
source_hash: "c5228d36"
translator: agent
reviewed_by: ""
---

Chương 5 đã theo dõi phương trình bậc hai ở Trung Quốc và Ấn Độ. Chương này theo dõi nó, rồi tới phương trình bậc ba, trong các sách viết bằng tiếng Ả Rập. Al-Khwarizmi viết cuốn sách về al-jabr và al-muqabala của ông vào phần đầu thế kỷ 9. Ông phát biểu sáu loại phương trình bằng lời, cho một quy tắc cho mỗi loại, và chứng minh các quy tắc bằng hình vẽ. Omar Khayyam liệt kê hai mươi lăm loại phương trình có bậc tới lập phương. Ông tìm một nghiệm của một phương trình bậc ba như giao điểm của hai đường cônic. Sharaf al-Din al-Tusi hỏi một phương trình bậc ba có bao nhiêu nghiệm dương. Năm 1424, al-Kashi tính $2\pi$ tới mười sáu chữ số thập phân bằng một đa giác có $3 \cdot 2^{28}$ cạnh. Mục cuối theo đại số của al-Khwarizmi sang tiếng Latinh. Chúng ta đọc mỗi tác giả qua một bản dịch tiếng Anh hoặc tiếng Pháp, hoặc qua một nghiên cứu của một nhà sử học, và chúng ta chứng minh mỗi phương pháp bằng ký hiệu hiện đại. @fig:arab-first-figure cho thấy hình vẽ thứ nhất của al-Khwarizmi, hình mà chương này bắt đầu.

::: figure fig:arab-first-figure {fig=f12-arab-first-figure width=0.45}
Hình vẽ thứ nhất của al-Khwarizmi cho $x^2 + 10x = 39$. Hình vuông $x^2$ có một hình chữ nhật chiều rộng $\frac52$ trên mỗi cạnh, và bốn hình vuông ở góc có diện tích $\frac{25}{4}$ hoàn thành một hình vuông cạnh $x + 5$. Theo [@rosen1831, pp. 13-15].
:::

## Mục tiêu

Sau chương này bạn có thể:

1. đưa một phương trình về một trong sáu loại của al-Khwarizmi bằng al-jabr và al-muqabala, giải nó bằng các quy tắc của ông, và chứng minh một quy tắc bằng hình vẽ của ông;
2. đếm hai mươi lăm loại của Khayyam, và nói loại nào trong số đó cần đến các đường cônic;
3. dựng một nghiệm dương của $x^3 + bx = c$ như giao điểm của một parabol và một đường tròn, và chứng minh phép dựng;
4. quyết định $x^3 + c = bx$ có bao nhiêu nghiệm dương, từ cận $2m^3$ với $m = \sqrt{b/3}$;
5. chặn sai số của đa giác của al-Kashi, và nói một nguồn đã mở cho biết gì về các bản dịch Latinh và niên đại của chúng.

## Kiến thức cần có

Từ Chương 2 bạn cần [[cut-and-paste-geometry|hình học cắt và ghép]] (@prop:meso-cut-and-paste) và [[sexagesimal-place-value|cách ghi số theo vị trí cơ số 60]]. Từ Chương 3 bạn cần [[application-of-areas|phép áp diện tích]] (@ex:eucl-ii5) và hai parabol của Menaechmus (@prop:eucl-menaechmus). Từ Chương 4 bạn cần các [[symptom-of-conic|tính chất đặc trưng]] của các đường cônic (@eq:arch-symptom). Từ các cuốn sách phổ thông, bạn cần [[completing-the-square|phương pháp hoàn thành bình phương]] và [[discriminant|biệt thức]] (@thm:qf-discriminant), cùng công thức nhân ba (@prop:dha-triple). G24 cho phương tích của một điểm (@prop:rax-power). N1 cho định lý giá trị trung gian (@thm:intermediate-value) và điểm bất động của một ánh xạ co (@thm:contraction-fixed-point).
