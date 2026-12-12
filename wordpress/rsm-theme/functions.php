<?php
/**
 * Relevant Search Media theme.
 * The design lives in assets/site.css and assets/site.js. Page content lives in Elementor, never in these files.
 */
if ( ! defined( 'ABSPATH' ) ) { exit; }
define( 'RSM_THEME_VERSION', '1.0.0' );

add_action( 'after_setup_theme', function () {
	load_theme_textdomain( 'rsm', get_template_directory() . '/languages' );
	add_theme_support( 'title-tag' );
	add_theme_support( 'post-thumbnails' );
	add_theme_support( 'html5', array( 'search-form', 'gallery', 'caption', 'style', 'script' ) );
	add_theme_support( 'custom-logo' );
	add_theme_support( 'responsive-embeds' );
	register_nav_menus( array( 'primary' => __( 'Main menu', 'rsm' ) ) );
	$GLOBALS['content_width'] = 1296;
} );

add_action( 'wp_enqueue_scripts', function () {
	$uri = get_template_directory_uri() . '/assets/'; $dir = get_template_directory() . '/assets/';
	wp_enqueue_style( 'rsm-site', $uri . 'site.css', array(), filemtime( $dir . 'site.css' ) );
	wp_enqueue_style( 'rsm-wp', $uri . 'wp.css', array( 'rsm-site' ), filemtime( $dir . 'wp.css' ) );
	wp_enqueue_script( 'rsm-site', $uri . 'site.js', array(), filemtime( $dir . 'site.js' ), array( 'in_footer' => true, 'strategy' => 'defer' ) );
	wp_add_inline_script( 'rsm-site', 'window.RSM_BASE=' . wp_json_encode( $uri ) . ';', 'before' );
}, 20 );
/* The header and footer are drawn after the head has closed; load their layout styles in the head so nothing jumps. */
add_action( 'wp_enqueue_scripts', function () {
	if ( ! function_exists( 'rsm_part_id' ) || ! class_exists( '\Elementor\Core\Files\CSS\Post' ) ) { return; }
	foreach ( array( 'header', 'footer' ) as $slot ) { $id = (int) rsm_part_id( $slot ); if ( $id ) { \Elementor\Core\Files\CSS\Post::create( $id )->enqueue(); } }
}, 30 );
add_action( 'wp_head', function () {
	$uri = get_template_directory_uri() . '/assets/fonts/';
	foreach ( array( 'sora.woff2', 'jakarta.woff2' ) as $f ) { printf( "<link rel=\"preload\" href=\"%s\" as=\"font\" type=\"font/woff2\" crossorigin>\n", esc_url( $uri . $f ) ); }
	echo "<meta name=\"theme-color\" content=\"#0B1033\">\n";
}, 1 );
/* The combined stylesheet was a second request the first paint had to wait for (about 1.1 s on a phone in the gate's lab). LiteSpeed builds it; once it has, put its text in the page itself. Root-relative font paths keep working inline. If the file is missing or unusually large, the link stays. */
add_filter( 'litespeed_buffer_after', function ( $html ) {
	$len = strlen( $html );
	return preg_replace_callback( '#<link data-optimized="2" rel="stylesheet" href="[^"]*/wp-content/litespeed/css/([a-f0-9]{8,64}\.css)(?:\?ver=[a-z0-9]+)?" ?/>#', function ( $m ) use ( $len ) {
		$f = WP_CONTENT_DIR . '/litespeed/css/' . $m[1];
		$css = is_readable( $f ) ? file_get_contents( $f ) : false;
		if ( false === $css || '' === $css || strlen( $css ) > 300000 || $len + strlen( $css ) > 245000 || false !== stripos( $css, '</style' ) ) { return $m[0]; }
		return '<style id="rsm-css">' . $css . '</style>';
	}, $html, 1 );
}, 20 );
/* Elementor's general stylesheet is 55 KB and pages use about a fifth of it. Visitors get the trimmed copy (qa/purge/README.md); signed-in editors keep the original. */
add_filter( 'style_loader_src', function ( $src, $handle ) {
	if ( 'elementor-frontend' !== $handle || is_admin() || is_user_logged_in() ) { return $src; }
	$f = get_template_directory() . '/assets/elementor.css';
	return is_readable( $f ) ? get_template_directory_uri() . '/assets/elementor.css?ver=' . filemtime( $f ) : $src;
}, 10, 2 );
/* jQuery is the one script that held up the first paint. Every script that needs it is already deferred and runs after it, in order, so it can be deferred too. Signed-in editors keep the default. */
add_filter( 'script_loader_tag', function ( $tag, $handle ) {
	if ( 'jquery-core' !== $handle || is_admin() || is_user_logged_in() || false !== strpos( $tag, ' defer' ) ) { return $tag; }
	return str_replace( ' src=', ' defer src=', $tag );
}, 10, 2 );
add_filter( 'body_class', function ( $c ) { $c[] = 'rsm'; return $c; } );
add_action( 'elementor/theme/register_locations', '__return_false' );

/** Header or footer built in Elementor (RSM Elements plugin); a plain fallback if it is missing. */
function rsm_site_part( $slot ) { return function_exists( 'rsm_render_part' ) && rsm_render_part( $slot ); }

require get_template_directory() . '/inc/setup.php';
