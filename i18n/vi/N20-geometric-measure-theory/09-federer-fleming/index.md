---
title: "Định lý compact của Federer và Fleming"
source: content/N20-geometric-measure-theory/09-federer-fleming/index.md
source_hash: "45b7d11e"
translator: agent
reviewed_by: ""
---

Hãy cắt hình vuông đơn vị thành các dây mảnh nằm ngang. Lấy $k$ dây, và cho mỗi dây mang phần $\frac1k$ của một đơn vị luồng. Trong @fig:fefl-opening các dây nhiều lên và mảnh đi, và tổng độ dài, tính cả các phần đó, luôn bằng $1$. Ở giới hạn không còn dây nào nữa, chỉ còn một luồng qua cả hình vuông. Giới hạn của các đường cong có thể là một thứ không phải đường cong.

::: figure fig:fefl-opening {fig=n20-fefl-opening width=0.95}
Các đoạn thẳng song song với số bội $\frac1k$ cho $k = 2, 5, 14$. Độ dày cho thấy số bội. Khối lượng bằng $1$ trong mỗi hình vuông, và giới hạn trải ra trên cả hình vuông.
:::

Điều này không thể xảy ra nếu mỗi dây mang một số nguyên. Năm 1960, Federer và Fleming chứng minh rằng một dãy bị chặn các dòng nguyên có một dãy con với giới hạn cũng là dòng nguyên. Chương này chứng minh định lý của họ. Sau đó chương giải bài toán Plateau cho các dòng: mỗi biên đóng có một phần lấp với khối lượng nhỏ nhất. Với một số mặt, chẳng hạn tập không điểm của các đa thức phức, chỉ một dạng vi phân đã chứng minh rằng chúng là tốt nhất.

## Mục tiêu

Sau chương này bạn có thể:

- đẩy một dòng lên lưới mà vẫn kiểm soát mọi khối lượng, và lấp một chu trình với một cận đẳng chu;
- tính các lát cắt theo các phép chiếu tọa độ, và từ chúng cho biết một dòng có khả trường hay không;
- phát biểu và chứng minh định lý đóng, định lý biên và định lý compact;
- tìm các dòng có khối lượng nhỏ nhất với biên cho trước, và nói rõ điều này không cho ta những gì;
- chứng minh bằng một dạng định cỡ rằng một mặt có diện tích nhỏ nhất, và tính các xích nhỏ nhất trên một lưới.

## Kiến thức cần có

Từ A2: dạng chuẩn của các toán tử chuẩn tắc thực (@cor:spec-real-normal-form). Từ N6: định lý Tonelli (@thm:fub-tonelli), bổ đề Fatou (@thm:mct-fatou) và định lý Radon-Nikodym (@thm:radn-radon-nikodym). Từ Chương 1: các phủ, mật độ và giới hạn yếu (@thm:hcov-besicovitch, @thm:hcov-density-comparison, @thm:hcov-weak-compactness). Từ Chương 2: mở rộng các ánh xạ Lipschitz (@thm:lipf-kirszbraun). Từ Chương 4: các tập khả trường cùng mặt phẳng tiếp xúc của chúng và công thức đối diện tích (@def:rcfb-rectifiable, @thm:rcfb-tangent, @thm:rcfb-coarea). Từ Chương 6: tính compact và bất đẳng thức Poincaré trong $BV$ (@thm:fper-compactness, @thm:fper-poincare).

Chương 8 được dùng ở mọi trang. Ta cần các dòng và khối lượng của chúng (@def:curr-current, @prop:curr-finite-mass), ảnh và nón (@prop:curr-lipschitz-image, @cor:curr-cone), các dòng chuẩn tắc và dòng nguyên (@def:curr-normal, @def:curr-integral), các lát cắt (@thm:curr-slicing) và chuẩn phẳng (@def:curr-flat-norm).

“Mục 9.3” và các cách viết tương tự chỉ các mục của chương này. Các hình lập phương đơn vị có đỉnh trong $\mathbb{Z}^n$ và các bội của chúng theo hệ số $\varepsilon$ tạo thành các lưới. Một *mặt* (face) của lưới luôn là tập đóng, với định hướng tự nhiên của nó.
