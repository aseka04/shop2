// Add to Cart AJAX
$(document).ready(function() {
    // Add to cart with AJAX
    $('.add-to-cart').click(function(e) {
        e.preventDefault();
        var productId = $(this).data('id');
        var quantity = $('#quantity').val() || 1;

        $.ajax({
            url: '/cart/add/' + productId + '/',
            method: 'POST',
            data: {
                'quantity': quantity,
                'csrfmiddlewaretoken': $('input[name=csrfmiddlewaretoken]').val()
            },
            success: function(response) {
                showNotification(response.message, 'success');
                updateCartCount(response.cart_total_items);
            },
            error: function(xhr) {
                showNotification('Error adding to cart', 'error');
            }
        });
    });

    // Add to wishlist
    $('.add-to-wishlist').click(function(e) {
        e.preventDefault();
        var productId = $(this).data('id');

        $.ajax({
            url: '/wishlist/add/' + productId + '/',
            method: 'POST',
            data: {
                'csrfmiddlewaretoken': $('input[name=csrfmiddlewaretoken]').val()
            },
            success: function(response) {
                showNotification(response.message, 'success');
            },
            error: function(xhr) {
                showNotification('Please login to add to wishlist', 'error');
            }
        });
    });

    // Search suggestions
    $('input[name="query"]').on('input', function() {
        var query = $(this).val();
        if (query.length > 2) {
            $.ajax({
                url: '/search-suggestions/',
                method: 'GET',
                data: {q: query},
                success: function(response) {
                    showSuggestions(response.suggestions);
                }
            });
        }
    });

    // Quick view modal
    $('.quick-view').click(function(e) {
        e.preventDefault();
        var productId = $(this).data('id');

        $.ajax({
            url: '/api/products/' + productId + '/',
            method: 'GET',
            success: function(response) {
                showQuickViewModal(response);
            }
        });
    });

    // Filter form auto-submit
    $('#filter-form select, #filter-form input').change(function() {
        $('#filter-form').submit();
    });

    // Infinite scroll
    let loading = false;
    $(window).scroll(function() {
        if ($(window).scrollTop() + $(window).height() > $(document).height() - 100) {
            if (!loading) {
                loadMoreProducts();
            }
        }
    });
});

// Notification function
function showNotification(message, type) {
    var notification = $('<div class="toast-notification alert alert-' + (type === 'success' ? 'success' : 'danger') + '">' +
        '<i class="fas fa-' + (type === 'success' ? 'check-circle' : 'exclamation-circle') + '"></i> ' +
        message +
        '</div>');

    $('body').append(notification);

    setTimeout(function() {
        notification.fadeOut(function() {
            $(this).remove();
        });
    }, 3000);
}

// Update cart count
function updateCartCount(count) {
    $('.badge.bg-danger').text(count);
}

// Show search suggestions
function showSuggestions(suggestions) {
    var suggestionBox = $('.suggestions-box');
    if (suggestionBox.length === 0) {
        suggestionBox = $('<div class="suggestions-box"></div>');
        $('input[name="query"]').after(suggestionBox);
    }

    if (suggestions.length > 0) {
        var html = '<ul class="list-group">';
        suggestions.forEach(function(item) {
            html += '<li class="list-group-item"><a href="' + item.url + '">' +
                    '<strong>' + item.name + '</strong><br>' +
                    '<small>$' + item.price + '</small></a></li>';
        });
        html += '</ul>';
        suggestionBox.html(html).show();
    } else {
        suggestionBox.hide();
    }
}

// Quick view modal
function showQuickViewModal(product) {
    var modal = `
        <div class="modal fade" id="quickViewModal" tabindex="-1">
            <div class="modal-dialog modal-lg">
                <div class="modal-content">
                    <div class="modal-header">
                        <h5 class="modal-title">${product.name}</h5>
                        <button type="button" class="btn-close" data-bs-dismiss="modal"></button>
                    </div>
                    <div class="modal-body">
                        <div class="row">
                            <div class="col-md-6">
                                <img src="${product.image || 'https://via.placeholder.com/300x300'}" class="img-fluid">
                            </div>
                            <div class="col-md-6">
                                <h4>$${product.price}</h4>
                                <p>${product.description || 'No description available'}</p>
                                <button class="btn btn-primary add-to-cart" data-id="${product.id}">
                                    Add to Cart
                                </button>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    `;

    $('body').append(modal);
    $('#quickViewModal').modal('show');

    $('#quickViewModal').on('hidden.bs.modal', function() {
        $(this).remove();
    });
}

// Load more products (infinite scroll)
let page = 2;
let loading = false;

function loadMoreProducts() {
    if (loading) return;
    loading = true;

    $.ajax({
        url: window.location.pathname,
        method: 'GET',
        data: {page: page},
        success: function(response) {
            var products = $(response).find('#products .col-md-4');
            if (products.length > 0) {
                $('#products').append(products);
                page++;
                loading = false;
            } else {
                // No more products to load
                $(window).off('scroll');
            }
        },
        error: function() {
            loading = false;
        }
    });
}

// Price slider
if ($('#price-slider').length) {
    $('#price-slider').slider({
        range: true,
        min: 0,
        max: 1000,
        values: [0, 1000],
        slide: function(event, ui) {
            $('#price-min').val(ui.values[0]);
            $('#price-max').val(ui.values[1]);
        }
    });
}

// Lazy load images
if ('IntersectionObserver' in window) {
    const imageObserver = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const img = entry.target;
                img.src = img.dataset.src;
                imageObserver.unobserve(img);
            }
        });
    });

    document.querySelectorAll('img[data-src]').forEach(img => {
        imageObserver.observe(img);
    });
}

// Smooth scroll
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({
                behavior: 'smooth',
                block: 'start'
            });
        }
    });
});

// Back to top button
$(window).scroll(function() {
    if ($(this).scrollTop() > 300) {
        $('#back-to-top').fadeIn();
    } else {
        $('#back-to-top').fadeOut();
    }
});

$('#back-to-top').click(function() {
    $('html, body').animate({scrollTop: 0}, 500);
    return false;
});